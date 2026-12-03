"""Execute the notebook on CUDA and retain its real outputs, including on failure.

Install first: python -m pip install nbclient nbformat ipykernel ultralytics==8.4.171
Run: python run_lab.py
"""
import os
from pathlib import Path
import sys


def main():
    os.environ.setdefault('PYTHONUTF8', '1')
    import torch
    import ultralytics
    import nbformat
    from nbclient import NotebookClient
    from jupyter_client.kernelspec import KernelSpecManager
    import json
    import tempfile

    if not torch.cuda.is_available():
        raise SystemExit('CUDA is required for the submission. Select a CUDA-enabled Python environment.')
    if ultralytics.__version__ != '8.4.171':
        raise SystemExit('Install the required version: python -m pip install ultralytics==8.4.171')
    root = Path(__file__).resolve().parent
    path = root / 'lab_day19_student.ipynb'
    notebook = nbformat.read(path, as_version=4)
    # Bind execution to this interpreter, not an unrelated global Jupyter kernel.
    with tempfile.TemporaryDirectory(prefix='lab19-kernel-') as tmp:
        spec = Path(tmp) / 'lab19'
        spec.mkdir()
        (spec / 'kernel.json').write_text(json.dumps({
            'argv': [sys.executable, '-m', 'ipykernel_launcher', '-f', '{connection_file}'],
            'display_name': 'Lab19 CUDA', 'language': 'python',
        }), encoding='utf-8')
        client = NotebookClient(notebook, timeout=None, kernel_name='lab19',
                                resources={'metadata': {'path': str(root)}})
        client.km = client.create_kernel_manager()
        client.km.kernel_spec_manager = KernelSpecManager(kernel_dirs=[tmp])
        try:
            client.execute()
        finally:
            nbformat.write(notebook, path)
            print(f'Saved notebook with actual execution outputs: {path}')
    for name in ('ket_qua.json', 'manifest_D19-v2.json'):
        if not (root / 'submission' / name).is_file():
            raise SystemExit(f'Missing submission/{name}; inspect final notebook output.')
    print('Execution finished. Notebook and both submission JSON files exist.')


if __name__ == '__main__':
    main()
