#include <cmath>
#include <vector>
#include <algorithm>
#include <fstream>
#include <iostream>
#include <iomanip>
#include <cassert>
#include <stdexcept>
#include <limits>
using namespace std;

double boundary(double t) {
    const double T[]={0,300,3600,39600,43200,72000};
    const double H[]={9.7,9.7,10.35,10.35,9.7,9.7};
    for(int j=0;j<5;j++) if(t<=T[j+1])
        return H[j]+(H[j+1]-H[j])*(t-T[j])/(T[j+1]-T[j]);
    return H[5];
}

int main(int argc,char**argv) {
    if(argc!=3) throw invalid_argument("solve bed.txt dt_seconds");
    ifstream in(argv[1]);
    int n,dx; if(!(in>>n>>dx) || n*dx!=700 || !(dx==2||dx==10))
        throw invalid_argument("invalid mesh");
    double dt=stod(argv[2]);
    if(!(dt==.2||dt==.4||dt==.5||dt==1.)) throw invalid_argument("only locked time steps");
    int steps=lround(72000/dt),stride=lround(60/dt);
    vector<double> z(n),h(n),next_h(n),q(n+1),f(n+1),a(n),eta(n);
    double lo=0.,max_h=0.;
    for(int i=0;i<n;i++) {
        if(!(in>>z[i]) || !isfinite(z[i])) throw runtime_error("invalid bed");
        h[i]=max(9.7-z[i],0.);
    }
    const double W=100.,g=9.81,nm=.03;
    const double vcell=dx*W;
    auto vol=[&](){long double out=0.;for(double v:h)out+=v*vcell;return out;};
    long double initial=vol(), cumulative=0.;
    long double maxres=0.;
    int limited=0;
    cout<<setprecision(12)<<fixed;
    cout<<"minute,stage_boundary_m,volume_m3,left_exchange_m3,point400_depth_m,point600_depth_m,point400_stage_m,point600_stage_m,max_residual_m3,limited_cell_steps,minimum_h_m,maximum_h_m\n";
    auto emit=[&](int minute,double H){
        cout<<minute<<','<<H<<','<<vol()<<','<<cumulative<<','<<h[400/dx]<<','<<h[600/dx]<<',';
        if(h[400/dx]>1.e-6) cout<<z[400/dx]+h[400/dx];
        cout<<',';
        if(h[600/dx]>1.e-6) cout<<z[600/dx]+h[600/dx];
        cout<<','<<maxres<<','<<limited<<','<<lo<<','<<max_h<<'\n';
    };
    emit(0,9.7);
    for(int k=0;k<steps;k++){
        double H=boundary(k*dt);
        for(int i=0;i<n;i++) eta[i]=z[i]+h[i];
        for(int j=0;j<n;j++){
            double left=j?eta[j-1]:H,right=eta[j];
            double top=max(j?z[j-1]:z[0],z[j]);
            double hf=max(max(left,right)-top,0.);
            if(hf<1.e-10){f[j]=0.;continue;}
            double grad=(right-left)/dx;
            f[j]=(q[j]-g*hf*dt*grad)/(1.+g*dt*nm*nm*abs(q[j])/pow(hf,7./3.));
        }
        f[n]=0.;
        for(int i=0;i<n;i++){
            double out=max(0.,-f[i])+max(0.,f[i+1]);
            double lim=h[i]*dx/dt;
            a[i]=(out>lim && out>0)?lim/out:1.;
            if(a[i]<1.) limited++;
        }
        for(int j=0;j<n;j++){
            if(f[j]<0.) f[j]*=a[j];
            else if(j) f[j]*=a[j-1];
        }
        for(int i=0;i<n;i++){
            double v=h[i]+dt/dx*(f[i]-f[i+1]);
            if(!isfinite(v)||v< -1.e-11) throw runtime_error("nonfinite or negative depth");
            lo=min(lo,v);h[i]=max(0.,v);max_h=max(max_h,h[i]);
        }
        q=f;
        cumulative+=f[0]*W*dt;
        long double res=abs((vol()-initial)-cumulative);
        maxres=max(maxres,res);
        if((k+1)%stride==0) emit((k+1)/stride,boundary((k+1)*dt));
    }
    if(maxres>=1.e-6) throw runtime_error("mass drift");
}
