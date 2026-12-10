"""Execute a notebook with Jupyter's in-process kernel in a fresh process."""
import os
from pathlib import Path
import sys
import nbformat
from ipykernel.inprocess.manager import InProcessKernelManager

root, source, out = map(lambda s:Path(s).resolve(),sys.argv[1:])
nb=nbformat.read(source,as_version=4)
nbformat.validate(nb)
os.chdir(root)
km=InProcessKernelManager()
km.start_kernel()
client=km.client()
client.start_channels()
try:
    for i,cell in enumerate((c for c in nb.cells if c.cell_type=='code'),1):
        msgid=client.execute(cell.source,store_history=True)
        outputs=[]
        started=False
        while True:
            msg=client.get_iopub_msg(timeout=15)
            typ,body=msg['msg_type'],msg['content']
            if typ=='status' and body['execution_state']=='starting' and not msg['parent_header']:
                continue
            parent=msg['parent_header'].get('msg_id')
            assert parent==msgid or (typ=='stream' and parent is None and started), (typ,body)
            if typ=='execute_input':
                started=True
            if typ=='status' and body['execution_state']=='idle':
                break
            if typ=='error':
                raise RuntimeError(f"cell {i}: {body['ename']}: {body['evalue']}")
            if typ=='stream':
                assert body['name']=='stdout'
                outputs.append(body['text'])
            else:
                assert typ in ('status','execute_input'),typ
        reply=client.get_shell_msg(timeout=15)
        assert reply['parent_header']['msg_id']==msgid
        assert reply['content']['status']=='ok' and reply['content']['execution_count']==i
        assert started and outputs
        cell.execution_count=i
        cell.outputs=[nbformat.v4.new_output('stream',name='stdout',text=''.join(outputs))]
finally:
    client.stop_channels()
    km.shutdown_kernel()
assert i==7
nbformat.validate(nb)
nbformat.write(nb,out)
for c in nb.cells:
    if c.cell_type=='code': print(c.outputs[0].text,end='')
