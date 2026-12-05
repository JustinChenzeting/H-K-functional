"""Vector and raster paper figures from the certified experiment tables."""
import ast
from collections import Counter
import csv
from fractions import Fraction
import os

from dimer_algebra import OUT, F, P, U, d, t
os.environ.setdefault('MPLCONFIGDIR', str(OUT/'.mplcache'))

import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
from blob_bounds import plot_data
from matplotlib.ticker import MaxNLocator


PAPER = OUT/'figs'/'paper'
BLUE, ORANGE, GREY = '#246085', '#a55318', '#515151'
PALE = '#c3dae6'
NAMES = ('dimer_roots', 'galois_survey', 'no_go_blobs', 'fragment_law',
         'fragment_charge_profile', 'relative_error')


def records(name):
    with (OUT/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))


def figure(rows=1, cols=2):
    fig, axes = plt.subplots(rows, cols, squeeze=False, layout='constrained',
                             figsize=(3.12*cols, 3.05*rows))
    for ax in axes.flat:
        ax.set_box_aspect(1)
        ax.tick_params(direction='out', length=3, width=.7)
    return fig, list(axes.flat)


def finish(fig, axes, name, positions=None):
    if len(axes)>1:
        for i,ax in enumerate(axes):
            x,y = (positions or {}).get(i,(.045,.955))
            ax.text(x,y,f'({chr(97+i)})', transform=ax.transAxes, va='top',
                    bbox=dict(facecolor='white', edgecolor='none', pad=0.5, alpha=.86))
    for ext in ('pdf','png'):
        opts = dict(metadata={'CreationDate': None, 'ModDate': None}) if ext=='pdf' else {}
        fig.savefig(PAPER/(name+'.'+ext), dpi=320, **opts)
    plt.close(fig)


def dimer():
    fig,(a,b) = figure()
    polys = P.subs({U:2,t:1})
    grid = np.linspace(0,1,241)
    branches = np.full((len(grid),4),np.nan)
    for i,x in enumerate(grid):
        poly = sp.Poly(polys.subs(d,sp.Rational(i,240)),F)
        values = [float((lo+hi)/2) for (lo,hi), _ in
                  poly.intervals(eps=sp.Rational(1,10**13))]
        branches[i,[0,3]] = [values[0], values[-1]]
        if len(values)==4:
            branches[i,1:3] = values[1:3]
    a.plot(grid,branches[:,0],color=BLUE,label='Physical root')
    a.plot(grid,branches[:,1:],color=GREY,ls='--',lw=1)
    a.plot([],[],color=GREY,ls='--',label='Other real roots')
    a.set(xlabel='Density imbalance |d|',ylabel='Root energy / t', title='Repulsion U/t = 2',
          ylim=(-2,4), xlim=(0,1))
    a.legend(loc='lower right')
    for val,color,marker,ls in ((.1,GREY,'x',':'),(2,BLUE,'o','-'),(50,ORANGE,'s','--')):
        # Draw markers only. The identity of the next distinct real root can jump.
        picked = sorted((float(row['d']),float(row['gap'])) for row in records('dimer_grid')
                        if float(row['U'])==val and float(row['d'])>=0)
        x,y=zip(*picked)
        b.plot(x,y,linestyle='none',color=color,marker=marker,fillstyle='none',
               label=f'U/t = {val:g}')
    b.set(xlabel='Density imbalance |d|', ylabel='Gap to next real root / t',
          yscale='log',ylim=(2e-3,20),xlim=(-.035,1.035),title='Distinct real roots')
    b.legend(loc='lower left')
    finish(fig,[a,b],NAMES[0])


def galois():
    data = records('galois_survey')
    fig,(a,b) = figure()
    groups=Counter(row['group'] for row in data)
    a.bar(['$S_6$','Other groups'],[groups['S6'],len(data)-groups['S6']],
          width=.58,color=BLUE)
    a.set(ylabel='Number of specializations',ylim=(0,len(data)*1.18),title='Galois groups')
    a.yaxis.set_major_locator(MaxNLocator(5,integer=True))
    for i,n in enumerate([groups['S6'],len(data)-groups['S6']]):
        a.text(i,n+1,str(n),ha='center',va='bottom')
    b.scatter([float(Fraction(row['U'])) for row in data],
              [float(Fraction(row['d'])) for row in data],
              s=16,facecolor='none',edgecolor=BLUE,linewidth=.9)
    b.axhline(0,color=GREY,lw=.65,ls=':')
    b.set(xscale='log', xlabel='Repulsion U/t',ylabel='Density imbalance d',
          title='Rational sample points',ylim=(-1,1))
    finish(fig,[a,b],NAMES[1])


def blobs():
    r,half,full,hartree = plot_data()
    fig,(a,b)=figure()
    a.fill_between(r,0,half,color=PALE)
    a.plot(r,half,color=BLUE,label='Upper bound')
    a.axhline(0,color=GREY,ls='--',label='Lower bound')
    a.set(xlabel='Half-blob separation R',ylabel='Interaction excess F − T$_W$',
          ylim=(-5e-7,1.3e-5),title='Two half charges and a unit spectator')
    a.legend(loc='center right')
    b.fill_between(r,full[:,0],full[:,1],color=PALE,
                   label='Unit charges, bounds')
    b.plot(r,hartree,color=ORANGE,label='Half charges, Hartree')
    b.plot(r[::15],1/(4*r[::15]),color=GREY,marker='o',ls='none',
           ms=3,fillstyle='none',label='1/(4R)')
    b.set(xlabel='Blob separation R',ylabel='Interaction energy (Ha)',xscale='log',
          yscale='log',title='Charge dependence')
    b.legend(loc='lower left')
    finish(fig,[a,b],NAMES[2])


def bands():
    fig,axes=figure(2,2)
    rows=[r for r in records('fragment_continuum') if r['nodes_per_fragment']=='17']
    for ax,key in zip(axes,dict.fromkeys(r['charges'] for r in rows)):
        block=[r for r in rows if r['charges']==key]
        r=np.array([float(b['R']) for b in block])
        phi=float(block[0]['Phi_dual'])
        ax.fill_between(r,phi,phi+np.array([float(b['bound']) for b in block]),
                        color=PALE,label='Two-sided band')
        ax.axhline(phi,ls='--',color=GREY,label='Separated limit')
        ax.plot(r,[float(b['full_dual']) for b in block],color=ORANGE,marker='o',
                ms=3,label='Grid inversion')
        ax.set(xscale='log',xlabel='Center separation R',ylabel='Universal energy (Ha)',
               title='Charges '+', '.join(f'{q:g}' for q in ast.literal_eval(key)))
    axes[0].legend(loc='upper right')
    finish(fig,axes,NAMES[3])


def profile():
    data=records('fragment_charge_profile')
    fig,(a,b)=figure()
    for ax,model,title in [(a,'soft continuum','Soft-Coulomb intervals'),
                           (b,'asymmetric Hubbard','Asymmetric Hubbard dimers')]:
        block=[r for r in data if r['model']==model]
        q=[float(r['q']) for r in block]
        e=np.array([float(r['Phi']) for r in block])
        ax.plot(q,e,color=BLUE,label='Fixed-shape energy')
        ix=np.argmin(abs(np.array(q)-1))
        ax.plot(q[ix],e[ix],color=ORANGE,ms=5,marker='o',label='Integer charge')
        if ax is b:
            ax.plot(q,[float(r['endpoint_chord']) for r in block],ls='--',
                    color=GREY,label='Integer chord')
        ax.set(xlabel='Charge on fragment A',ylabel='Separated energy (Ha)' if ax is a
               else 'Separated energy / t',title=title,xlim=(0,2))
        ax.legend(loc='upper center',bbox_to_anchor=(.5,.99),facecolor='white')
    finish(fig,[a,b],NAMES[4])


def relative():
    # Product of three compact 1D bumps inside the ball of radius a: each
    # coordinate width is a/sqrt(3), so the 3D kinetic bound is 9 times the 1D one.
    soft=records('fragment_scaling')
    hard=records('fragment_scaling_coulomb')
    fig,axes=figure()
    gamma=np.geomspace(1e-12,1e-2,330)
    for ax,is_soft in zip(axes,[True,False]):
        for k,color,ls in ((2,BLUE,'-'),(4,ORANGE,'--'),(8,GREY,'-.')):
            if is_soft:
                r=next(r for r in soft if int(r['k'])==k)
                num=float(r['Delta_over_gamma_lower'])
                den=num/float(r['dilute_lower_limit'])
                tw=12800
                data=[r for r in soft if int(r['k'])==k and float(Fraction(r['gamma']))<=.01]
                for point in data:
                    scale=float(Fraction(point['gamma']))
                    assert abs(num/(den+2**k*tw*scale)-float(point['relative_error_lower']))<3e-14
            else:
                r=next(r for r in hard if int(r['k'])==k)
                num=float(Fraction(r['exact_lower']))
                den=float(Fraction(r['exact_sum_upper']))
                tw=9*12800
            ax.plot(gamma,num/(den+2**k*tw*gamma),color=color,ls=ls,label=f'Order {k-1}')
        ax.set(xscale='log',xlabel='Density scale γ',ylabel='Relative error lower bound',
               xlim=(gamma[0],gamma[-1]),ylim=(0,1),title='Co-scaled soft Coulomb' if is_soft
               else 'Three-dimensional Coulomb')
        ax.set_xticks([1e-12,1e-9,1e-6,1e-3])
    axes[-1].legend(loc='upper right')
    finish(fig,axes,NAMES[5])


def main():
    # Matplotlib's shipped sans font makes all exports portable across installations.
    mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'axes.titlesize':8,
                         'axes.labelsize':8,'legend.fontsize':8,'xtick.labelsize':8,
                         'ytick.labelsize':8,'axes.linewidth':.7,'lines.linewidth':1.55,
                         'legend.frameon':False,'pdf.fonttype':42,'mathtext.fontset':'dejavusans'})
    PAPER.mkdir(parents=True,exist_ok=True)
    for draw in (dimer,galois,blobs,bands,profile,relative):
        draw()
    print('Six vector PDFs and six PNGs, 320 dpi; branch isolations width <= 1e-13.')


if __name__=='__main__':
    main()
