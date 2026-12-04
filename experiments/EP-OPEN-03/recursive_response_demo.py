"""EP-OPEN-03 classical illustrative model; dimensionless, not native EP.
Run with Python 3, numpy and scipy. No fitted parameters.
"""
import numpy as np
from scipy.integrate import solve_ivp
import json

# state: x1,x2,p1,p2,a,pa. Unit masses; k(a)=2+tanh(a).
def rhs(t,z,dynamic=True):
    x1,x2,p1,p2,a,pa=z
    r=x2-x1; k=2+np.tanh(a); f=k*r
    return np.array([p1,p2,f,-f,pa if dynamic else 0.,-a-.5*(1-np.tanh(a)**2)*r*r if dynamic else 0.])

def energy(z):
    x1,x2,p1,p2,a,pa=z
    return .5*(p1*p1+p2*p2+pa*pa+a*a+(2+np.tanh(a))*(x2-x1)**2)

def run(v,h,dynamic=True):
    t=np.linspace(0,8,1601)
    y0=[0,0,-v,v,0,0]
    sol=solve_ivp(lambda t,z:rhs(t,z,dynamic),(0,8),y0,t_eval=t,method='DOP853',rtol=1e-11,atol=1e-13,max_step=h)
    assert sol.success
    z=sol.y
    return z,dict(energy_drift=float(np.max(abs(energy(z)-energy(z[:,0])))),momentum_drift=float(np.max(abs(z[2]+z[3]))),max_link_change=float(np.max(abs(z[4]))),max_stiffness_change=float(np.max(abs(np.tanh(z[4])))))

def main():
    out={}
    for v in [.25,1.]:
        z,m=run(v,.02); fine,mf=run(v,.01); control,mc=run(v,.01,False)
        out[str(v)]={'dynamic':mf,'frozen':mc,'step_difference':float(np.max(abs(z-fine))),'relative_coordinate_difference':float(np.max(abs((fine[1]-fine[0])-(control[1]-control[0]))))}
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
