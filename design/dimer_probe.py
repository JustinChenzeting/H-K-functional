import sympy as sp
E,x,d,U,t,F=sp.symbols('E x d U t F',real=True)
H=sp.Matrix([[U+x,0,-sp.sqrt(2)*t],[0,U-x,-sp.sqrt(2)*t],[-sp.sqrt(2)*t,-sp.sqrt(2)*t,0]])
p=sp.expand((H-E*sp.eye(3)).det())
print('char poly:',sp.factor(p))
pE=sp.diff(p,E); px=sp.diff(p,x)
q1=sp.expand(p.subs(E,F+x*d)); q2=sp.expand((d*pE+px).subs(E,F+x*d))
R=sp.resultant(q1,q2,x)
R=sp.factor(R)
print('resultant factors:')
for f,m in sp.factor_list(R)[1]:
    print(' deg_F=',sp.degree(f,F),' mult',m,':',sp.factor(f) if sp.degree(f,F)<=1 else '')
    if sp.degree(f,F)>1: print('   poly in F:',sp.collect(sp.expand(f),F))
