# carica VoxCPM2 in poca memoria: i pesi nascono già in bfloat16
import torch,torch.nn as nn,contextlib
from voxcpm import VoxCPM
from voxcpm.model import voxcpm2 as mv
L0,E0=nn.Linear.__init__,nn.Embedding.__init__
C=mv.VoxCPM2Model;I0=C.__init__
def L(s,*a,**k):k.setdefault('dtype',torch.bfloat16);L0(s,*a,**k)
def E(s,*a,**k):k.setdefault('dtype',torch.bfloat16);E0(s,*a,**k)
def I(s,*a,**k):
    r=(nn.Linear.reset_parameters,nn.Embedding.reset_parameters)
    nn.Linear.__init__,nn.Embedding.__init__=L,E;nn.Linear.reset_parameters=nn.Embedding.reset_parameters=lambda s:None
    try:I0(s,*a,**k)
    finally:nn.Linear.__init__,nn.Embedding.__init__=L0,E0;nn.Linear.reset_parameters,nn.Embedding.reset_parameters=r
C.__init__=I
mv.load_file=lambda *a,**k:{}
def carica(p):
    from safetensors import safe_open
    import resource
    m=VoxCPM.from_pretrained(p,load_denoiser=False,optimize=False,device='cpu');t=m.tts_model;S={**dict(t.named_parameters()),**dict(t.named_buffers())};n=0
    with torch.no_grad(),safe_open(p+'/model.safetensors','pt') as f:
        for k in f.keys():
            if k in S:S[k].copy_(f.get_tensor(k));n+=1
            else:print('chiave ignota',k)
    miss=[k for k,_ in t.named_parameters() if not k.startswith('audio_vae') and k not in set(f.keys())] if False else []
    print('pesi',n,'di',sum(not k.startswith('audio_vae') for k,_ in t.named_parameters()),'picco GB',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,1),flush=True)
    return m
