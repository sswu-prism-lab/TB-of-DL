#!/usr/bin/env python3
"""Make the Korean and the English figure of a notebook from one and the same run.

    python3 tools/make_fig_pair.py NOTEBOOK.ipynb OUT/ko ko CLOCK.pkl NanumGothic.ttf x > log.txt

The notebook runs once with Korean labels and saves its figure in OUT/ko. Then the random state is
put back, the cell that draws the figure runs again with English labels, and that figure goes to
OUT/en (create both folders first). So the numbers in the two editions are identical even when they
depend on the machine or on the clock. The clock readings are stored in CLOCK.pkl; with REPLAY=1 in
the environment a later run gets the same readings, which allows changing a label without changing
the measured times. The last argument 'scale' scales the other literal figsizes too. If the notebook
builds label strings in an earlier cell, Hangul stays in the English figure (check_en_figs.py finds
it): run once more with 'en' in place of 'ko' and OUT/en as the folder. The output
(log.txt) holds the numbers that the text quotes.
"""
import json, os, re, sys, time, pickle
nb_path,out,mode,clock,font,scale=sys.argv[1:7]
os.environ['MPLBACKEND']='Agg'
nb=json.load(open(nb_path,encoding='utf-8'))
SEP='\n#%%CELL\n'
src=SEP.join(''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code')
src,a=re.subn(r'^SAVE_PDF\s*=\s*False','SAVE_PDF = True',src,count=1,flags=re.M)
src,b=re.subn(r"^FIG_DIR\s*=\s*'[^']*'",'FIG_DIR = '+repr(out),src,count=1,flags=re.M)
sf=("import matplotlib.font_manager as _fm\n_fm.fontManager.addfont(%r)\n"
    "plt.rcParams['font.family'] = _fm.FontProperties(fname=%r).get_name()\n"
    "plt.rcParams['axes.unicode_minus'] = False\n")%(font,font)
if mode=='en':
    src,c=re.subn(r'^(if KO_FONT(?: is None)?:)',lambda m:'KO_FONT = None\n'+sf+m[1],src,count=1,flags=re.M)
else:
    src,c=re.subn(r'^(if KO_FONT(?: is None)?:)',lambda m:sf+"KO_FONT = plt.rcParams['font.family'][0]\n"+m[1],src,count=1,flags=re.M)
src=re.sub(r'figsize=\(10\.8, 6\.9\)','figsize=(8.3, 5.3)',src)
if scale=='scale':
    k=8.3/10.8
    src=re.sub(r'figsize=\(\s*([\d.]+)\s*,\s*([\d.]+)\s*\)',lambda m:m[0] if m[1]=='8.3' else 'figsize=(%.4g, %.4g)'%(float(m[1])*k,float(m[2])*k),src)
assert a==1 and b==1 and c==1,(a,b,c)
src=src.replace('plt.show()','plt.close("all")')
os.chdir(os.path.dirname(os.path.abspath(nb_path)))
import numpy, matplotlib.pyplot
try: import torch
except Exception: pass
RP = mode=='en' or os.environ.get('REPLAY')
real={n:getattr(time,n) for n in('time','perf_counter','process_time','perf_counter_ns')}
rec={n:[] for n in real}
if RP and os.path.exists(clock):
    rec=pickle.load(open(clock,'rb')); pos={n:0 for n in rec}
    def mk(n):
        def g():
            i=pos[n]; pos[n]+=1
            if i<len(rec[n]): return rec[n][i]
            print('CLOCK OVERRUN',n,file=sys.stderr); return rec[n][-1] if rec[n] else real[n]()
        return g
else:
    def mk(n):
        def g():
            v=real[n](); 
            if sys._getframe(1).f_code.co_filename==nb_path: rec[n].append(v)
            return v
        return g
if RP:
    _mk=mk
    def mk(n):
        r=_mk(n)
        return lambda: r() if sys._getframe(1).f_code.co_filename==nb_path else real[n]()
for n in real: setattr(time,n,mk(n))
t=real['time']()
G={'__name__':'__main__'}
if mode=='en': exec(compile(src,nb_path,'exec'),G)
else:
    import copy, traceback, warnings
    for cell in src.split(SEP):
        fig=re.search(r'save_book_fig\(\s*fig',cell) and 'def save_book_fig' not in cell
        if fig:
            gens={k:copy.deepcopy(v.bit_generator.state) for k,v in G.items() if isinstance(v,numpy.random.Generator)}
            ns=numpy.random.get_state(); ts=torch.get_rng_state() if 'torch' in globals() else None
            nr={n:len(rec[n]) for n in rec}
        exec(compile(cell,nb_path,'exec'),G)
        if fig:
            after=({k:copy.deepcopy(G[k].bit_generator.state) for k in gens},numpy.random.get_state(),torch.get_rng_state() if ts is not None else None)
            for k,v in gens.items(): G[k].bit_generator.state=v
            numpy.random.set_state(ns); 
            if ts is not None: torch.set_rng_state(ts)
            kf,fd=G['KO_FONT'],G['FIG_DIR']; G['KO_FONT']=None; G['FIG_DIR']=out.rstrip('/')[:-2]+'en'
            so=sys.stdout; sys.stdout=open(os.devnull,'w')
            try: exec(compile(cell,nb_path,'exec'),G)
            except Exception: print('EN PASS FAILED',traceback.format_exc()[-600:],file=sys.stderr)
            finally:
                sys.stdout=so; G['KO_FONT']=kf; G['FIG_DIR']=fd
            for k,v in after[0].items(): G[k].bit_generator.state=v
            numpy.random.set_state(after[1])
            if ts is not None: torch.set_rng_state(after[2])
if not RP: pickle.dump(rec,open(clock,'wb'))
print('ELAPSED %.1f'%(real['time']()-t),file=sys.stderr)
