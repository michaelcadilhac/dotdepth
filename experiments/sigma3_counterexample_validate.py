#!/usr/bin/env python3
"""Validate screened candidates against the modified Pi_2 expansion.

Full expansion runs and independent PBPol saturation have separate limits.
Only a positive witness outside a halted expansion is a counterexample.
"""
import argparse
from collections import Counter
import contextlib
import json
from pathlib import Path
import pickle
import signal
import subprocess
import time

from full_expansion_sigma3 import run
import full_expansion_sigma3
from full_expansion_sigma1 import Expansion
from sigma3_saturation import sigma3, Found
from sigma2_tightness_search import tightness_failure


def timeout(*_):raise TimeoutError('per-candidate time limit')


class CompleteByTightness(Exception):
    pass


class CompleteByComponentUpper(Exception):
    pass


class PartialProjectedOracle(Exception):
    pass


def minimize_generators(generators,transitions):
    """Delete redundant letters, preserving the entire expansion monoid."""
    kept=list(range(len(generators)))
    for omit in tuple(kept):
        remaining=[a for a in kept if a!=omit]
        seen={0};queue=[0]
        for x in queue:
            for a in remaining:
                y=transitions[x][a]
                if y not in seen:
                    seen.add(y);queue.append(y)
        if len(seen)==len(transitions):kept=remaining
    return [generators[a] for a in kept],[[row[a] for a in kept] for row in transitions]


def nonidempotent_diagnostic(table,elements,rows,allowed,terminal=None):
    """The sound omega sandwich for all Pi_2-pair sources, not only idempotents."""
    ex=Expansion(table)
    missing=set()
    witnesses={}
    uncovered=[]
    maxima=Expansion.maximal(terminal if terminal is not None else elements)
    for i,(s,F) in enumerate(elements):
        power=(s,F)
        while ex.multiply(power,power)!=power:
            power=ex.multiply(power,(s,F))
        e,G=power
        out=ex.product(ex.product(G,rows[i]),G)
        joint=G|out
        if not any(s==e and joint&~H==0 for s,H in maxima):
            uncovered.append((i,(s,F),(e,joint)))
        for t in ex.members(out):
            if (e,t) not in allowed:
                missing.add((e,t));witnesses.setdefault((e,t),(i,(s,F),power,rows[i]))
    return missing,witnesses,uncovered


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('directory',type=Path)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--engine',type=Path,default=Path('/tmp/dotdepth-full-expansion-sigma2-active'))
    p.add_argument('--projected-engine',type=Path)
    p.add_argument('--certified-deadline',action='store_true',
                   help='Use internal deadline and retain a certified positive lower relation on timeout')
    p.add_argument('--trials',type=int,default=30)
    p.add_argument('--min-size',type=int,default=1)
    p.add_argument('--max-size',type=int,default=250)
    p.add_argument('--oracle-timeout',type=float,default=15)
    p.add_argument('--validation-timeout',type=int,default=30)
    p.add_argument('--start',type=int,default=0)
    args=p.parse_args()
    args.output.mkdir(exist_ok=True)
    signal.signal(signal.SIGALRM,timeout)
    original_oracle=full_expansion_sigma3.sigma2_oracle
    last_oracle={}
    current_input={}
    oracle_round=[0]
    def remembered_oracle(elements,generators,transitions,engine,input_path,timeout):
        ex=Expansion(current_input['table'])
        relation=ex.graph(elements)
        if last_oracle:
            missing,witnesses,uncovered=nonidempotent_diagnostic(
                ex.table,last_oracle['elements'],last_oracle['rows'],relation,elements)
            diagnostic={'ordinary_update_source_size':len(last_oracle['elements']),
                        'ordinary_update_target_size':len(elements),
                        'strong_pairs_missing_after_update':len(missing),
                        'strong_ratings_not_dominated_after_update':len(uncovered)}
            print(json.dumps(diagnostic),flush=True)
            if missing or uncovered:
                cert={'input':current_input.copy(),'source':last_oracle.copy(),
                      'target':elements,'missing_pairs':missing,'witnesses':witnesses,
                      'uncovered_ratings':uncovered,'diagnostic':diagnostic}
                save=input_path.with_suffix(f'.step-{len(last_oracle["elements"])}-strong-deficit.pkl')
                pickle.dump(cert,save.open('wb'))
        if current_input.get('component_projection_verified') and relation==current_input.get('sigma3_component_upper'):
            raise CompleteByComponentUpper(len(relation))
        if current_input.get('sigma2_pairs') is not None:
            if tightness_failure(ex.table,current_input['sigma2_pairs'],relation) is None:
                raise CompleteByTightness(len(relation))
        generators,transitions=minimize_generators(generators,transitions)
        if args.projected_engine is None:
            rows,stats=original_oracle(elements,generators,transitions,engine,input_path,timeout)
        elif not args.certified_deadline:
            rows,stats=full_expansion_sigma3.projected_sigma2_oracle(
                current_input['table'],elements,generators,transitions,
                args.projected_engine,input_path,timeout)
        else:
            stage=oracle_round[0];oracle_round[0]+=1
            table_path=input_path.with_suffix(f'.round-{stage}.txt')
            projection=table_path.with_suffix('.projection.txt')
            positive=table_path.with_suffix('.positive.json')
            transcript=table_path.with_suffix('.projected.jsonl')
            full_expansion_sigma3.write_expansion_table(elements,generators,transitions,table_path)
            with projection.open('w') as out:
                out.write(str(len(current_input['table']))+'\n')
                out.write(' '.join(str(s) for s,F in elements)+'\n')
                for row in current_input['table']:out.write(' '.join(map(str,row))+'\n')
            proc=subprocess.run([str(args.projected_engine),str(table_path),str(projection),
                                 '1500000',str(positive),str(timeout)],
                                text=True,capture_output=True,timeout=timeout+30)
            table_path.with_suffix('.log').write_text(proc.stderr)
            if proc.returncode not in (0,3):
                raise RuntimeError(f'Projected oracle exited {proc.returncode}: {proc.stderr[-1500:]}')
            transcript.write_text(proc.stdout)
            events=[json.loads(line) for line in proc.stdout.splitlines()]
            rows=[0]*len(elements)
            for s,x in events[-1]['projected_sigma2_pairs']:rows[x]|=1<<s
            stats=events[0]
            assert bool(stats['complete'])==(proc.returncode==0)
            stats.update(table_path=str(table_path),projection_path=str(projection),
                         positive_certificate=str(positive),transcript=str(transcript))
        stats['oracle_generators']=len(generators)
        last_oracle.clear();last_oracle.update(elements=elements,rows=rows,stats=stats)
        pickle.dump(last_oracle,input_path.with_suffix('.last-oracle.pkl').open('wb'))
        if stats.get('complete') is False:raise PartialProjectedOracle(stats)
        return rows,stats
    full_expansion_sigma3.sigma2_oracle=remembered_oracle
    paths=sorted(args.directory.glob('candidate-*.pkl'),key=lambda p:(int(p.stem.split('-')[-1]),p.name))
    counts=Counter();started=time.monotonic()
    eligible=0
    for path in paths:
        d=pickle.load(path.open('rb'));n=len(d['table'])
        if not args.min_size<=n<=args.max_size:continue
        eligible+=1
        if eligible<=args.start:continue
        if counts['attempted']>=args.trials:break
        counts['attempted']+=1;before=time.monotonic()
        last_oracle.clear()
        oracle_round[0]=0
        current_input.clear();current_input.update(d)
        name=path.stem;out=args.output/(name+'-expansion.pkl')
        event={'candidate':str(path),'size':n}
        try:
            with (args.output/(name+'-expansion.log')).open('w') as log,contextlib.redirect_stdout(log):
                result=run(d,args.engine,out,cap=12000,timeout=args.oracle_timeout)
        except (CompleteByTightness,CompleteByComponentUpper) as complete:
            tight=isinstance(complete,CompleteByTightness)
            reason='proved_complete_by_tightness' if tight else 'proved_complete_by_component_upper'
            counts[reason]+=1
            result=pickle.load(out.open('rb'))
            result['all_sigma3_pairs_present']=True
            result['completeness_certificate']='multiplicativity, diagonals, soundness, and exact-Sigma2 tightness' if tight else 'equality with pullback of exact component graphs intersected with Sigma2 and Pi2'
            pickle.dump(result,out.open('wb'))
            event.update(result=reason,graph_size=complete.args[0],
                         history=result['history'],algorithm_halted=result['halted'],
                         final_graph_tight=tightness_failure(d['table'],d['sigma2_pairs'],result['pairs']) is None,
                         graph_growth_after_first=len(result['history'])>2 and len(result['pairs'])>result['history'][1]['graph_size'])
        except PartialProjectedOracle:
            ex=Expansion(d['table'],12000);source=last_oracle['elements'];updates=[]
            for i,(s,F) in enumerate(source):
                G=F
                if ex.table[s][s]==s and ex.product(F,F)==F:
                    G|=ex.product(ex.product(F,last_oracle['rows'][i]),F)
                updates.append((s,G))
            lower,gs,tr=ex.generate(updates);relation=ex.graph(lower)
            tight=tightness_failure(ex.table,d['sigma2_pairs'],relation) is None
            missing,witnesses,uncovered=nonidempotent_diagnostic(
                ex.table,source,last_oracle['rows'],relation,lower)
            partial={'input':d,'source_oracle':last_oracle.copy(),'elements':lower,
                     'generators':gs,'transitions':tr,'pairs':relation,
                     'tight':tight,'strong_missing':missing,'strong_witnesses':witnesses,
                     'strong_uncovered':uncovered}
            saved=args.output/(name+'-partial-next.pkl');pickle.dump(partial,saved.open('wb'))
            reason='partial_proved_complete_by_tightness' if tight else 'partial_oracle_inconclusive'
            counts[reason]+=1
            event.update(result=reason,source_size=len(source),lower_next_size=len(lower),
                         lower_graph_size=len(relation),new_sound_pairs=len(relation-ex.graph(source)),
                         strong_pair_deficits=len(missing),strong_rating_deficits=len(uncovered),
                         certificate=str(saved))
        except Exception as exc:
            counts['expansion_incomplete']+=1
            event.update(result='expansion_incomplete',exception=type(exc).__name__,detail=str(exc)[:160])
        else:
            counts['halted']+=1
            event['history']=result['history']
            event['graph_size']=len(result['pairs'])
            event['graph_growth_after_first']=len(result['history'])>2 and len(result['pairs'])>result['history'][1]['graph_size']
            event['final_graph_tight']=tightness_failure(d['table'],d['sigma2_pairs'],result['pairs']) is None if 'sigma2_pairs' in d else None
            event['iterated_and_final_nontight']=event['graph_growth_after_first'] and event['final_graph_tight'] is False
            event['maxima_plateau_changes_elements']=set(result['expansions'][-2])!=set(result['expansions'][-1])
            missing,witnesses,uncovered=nonidempotent_diagnostic(d['table'],last_oracle['elements'],last_oracle['rows'],result['pairs'],result['expansions'][-1])
            event['nonidempotent_sandwich_missing']=len(missing)
            event['strong_ratings_not_dominated']=len(uncovered)
            if uncovered:
                pickle.dump({'input':d,'expansion':result,'last_oracle':last_oracle.copy(),
                             'uncovered_ratings':uncovered},
                            (args.output/(name+'-covering-deficit.pkl')).open('wb'))
            if missing:
                counts['counterexamples']+=1
                result['nonidempotent_sandwich_witnesses']=witnesses
                result['last_oracle']=last_oracle.copy()
                cert=args.output/(name+'-SANDWICH-COUNTEREXAMPLE.pkl')
                pickle.dump(result,cert.open('wb'))
                event.update(result='COUNTEREXAMPLE',pairs=sorted(missing),certificate=str(cert))
                print(json.dumps(event),flush=True)
                break
            signal.alarm(args.validation_timeout)
            try:
                truth=sigma3(d['table'],d['content_states'],result['pairs'],cap=10000,roundcap=15,subset_cap=14)
            except Found as found:
                counts['counterexamples']+=1
                result['genuine_sigma3_witness']=found.args
                cert=args.output/(name+'-COUNTEREXAMPLE.pkl')
                pickle.dump(result,cert.open('wb'))
                event.update(result='COUNTEREXAMPLE',pair=found.args[0],certificate=str(cert))
            except (TimeoutError,OverflowError) as exc:
                counts['sigma3_inconclusive']+=1
                event.update(result='sigma3_inconclusive',exception=type(exc).__name__)
            else:
                complete=truth['stable'] and truth['subset_exhaustive']
                counts['independent_exact_match' if complete else 'sigma3_inconclusive']+=1
                event.update(result='independent_exact_match' if complete else 'sigma3_inconclusive',
                             S_size=truth['S_size'],U_size=truth['U_size'],
                             stable=truth['stable'],subset_exhaustive=truth['subset_exhaustive'])
                pickle.dump(truth,(args.output/(name+'-saturation.pkl')).open('wb'))
            finally:signal.alarm(0)
        event['seconds']=round(time.monotonic()-before,3)
        event['counts']=dict(counts)
        print(json.dumps(event),flush=True)
        (args.output/'status.json').write_text(json.dumps(event,indent=2)+'\n')
        Expansion.members.cache_clear();Expansion.product.cache_clear()
        if counts['counterexamples']:break
    print(json.dumps({'finished':True,'counts':dict(counts),'seconds':round(time.monotonic()-started,3)}),flush=True)


if __name__=='__main__':main()
