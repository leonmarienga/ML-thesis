"""Kernel execution and portable, independent output comparison."""
from pathlib import Path
from contextlib import redirect_stdout
import io,json,sys

def source(c):
    s=c['source']
    return ''.join(s) if isinstance(s,list) else s

def target():
    check=json.loads(Path('Appendix_U.executed.ipynb').read_text())
    return [(c['execution_count'],''.join(''.join(x['text']) for x in c['outputs'])) for c in check['cells'] if c['cell_type']=='code']

if len(sys.argv)==2 and sys.argv[1]=='--plain':
    src=json.loads(Path('Appendix_U.ipynb').read_text())
    state={}
    computed=[]
    for i,c in enumerate((c for c in src['cells'] if c['cell_type']=='code'),1):
        text=io.StringIO()
        with redirect_stdout(text):
            exec(compile(source(c),c['id'],'exec'),state)
        computed.append((i,text.getvalue()))
    assert computed==target()
    print(f'PASS: {len(computed)} standard-library cells match Jupyter counts and stdout.')
else:
    import nbformat
    from ipykernel.inprocess.manager import InProcessKernelManager
    nb=nbformat.read('Appendix_U.ipynb',as_version=4)
    nbformat.validate(nb)
    manager=InProcessKernelManager()
    manager.start_kernel()
    client=manager.client()
    client.start_channels()
    try:
        for c in nb.cells:
            if c.cell_type!='code':
                continue
            mid=client.execute(c.source,store_history=True)
            reply=client.get_shell_msg(timeout=90)
            assert reply['parent_header']['msg_id']==mid
            content=reply['content']
            if content['status']!='ok':
                raise RuntimeError('\n'.join(content.get('traceback',[str(content)])))
            c.execution_count=content['execution_count']
            streams=[]
            while True:
                msg=client.get_iopub_msg(timeout=90)
                k,body=msg['msg_type'],msg['content']
                sender=msg['parent_header'].get('msg_id')
                assert sender==mid or (k=='stream' and sender is None)
                if k=='status' and body['execution_state']=='idle':
                    break
                if k=='stream':
                    assert body['name']=='stdout'
                    streams.append(body['text'])
                else:
                    assert k in ('status','execute_input'),k
            assert streams
            c.outputs=[nbformat.v4.new_output('stream',name='stdout',text=''.join(streams))]
    finally:
        client.stop_channels()
        manager.shutdown_kernel()
    nbformat.validate(nb)
    nbformat.write(nb,'Appendix_U.executed.ipynb')
    count=target()
    assert len(count)==7 and [n for n,t in count]==list(range(1,8))
    print(f'PASS: in-process Jupyter executed {len(count)} code cells without error.')
