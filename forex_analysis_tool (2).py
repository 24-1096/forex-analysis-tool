# --------------------------- SINGLE-COMMAND LAUNCHER FOR FOREX ANALYSIS TOOL ---------------------------

import os
import sys
import zipfile
import subprocess

# Ensure current directory is in PYTHONPATH
sys.path.insert(0, os.path.abspath('.'))

# Attempt import of forex_analysis_tool
try:
    import forex_analysis_tool
    from forex_analysis_tool import OandaConnectorV2, OrderManager, DEFAULT_CONFIG, SessionLocal
    module_available = True
except ModuleNotFoundError:
    print("Warning: 'forex_analysis_tool.py' not found. Paper trading will be skipped.")
    module_available = False

# --------------------------- 1) Package project ---------------------------
project_files = [
    'forex_analysis_tool.py',
    'requirements.txt',
    'Dockerfile',
    'streamlit_app.py',
    'tests',
    '.github/workflows',
]
output_zip = 'forex_analysis_tool_package.zip'

with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
    for f in project_files:
        if os.path.isdir(f):
            for root, dirs, files in os.walk(f):
                for file in files:
                    full_path = os.path.join(root, file)
                    zipf.write(full_path, os.path.relpath(full_path, '.'))
        elif os.path.isfile(f):
            zipf.write(f, f)

print(f'Project packaged into {output_zip}')

# --------------------------- 2) Run first paper trade if possible ---------------------------
if module_available and 'OANDA_API_KEY' in os.environ and 'OANDA_ACCOUNT_ID' in os.environ:
    try:
        connector = OandaConnectorV2(
            account_id=os.environ['OANDA_ACCOUNT_ID'],
            api_key=os.environ['OANDA_API_KEY'],
            practice=True,
            paper_trade=True
        )
        om = OrderManager(db_session_factory=SessionLocal, connector=connector)

        first_order = om.create_order(
            client_ext_id='paper_first_trade',
            instrument='EUR/USD',
            units=1000,
            side=1,
            paper=True
        )
        print('First paper trade created:', first_order)
    except Exception as e:
        print('Error creating first paper trade:', e)
else:
    print('Paper trading skipped. Ensure module and OANDA credentials are available.')

# --------------------------- 3) Launch Streamlit UI ---------------------------
try:
    print('Launching Streamlit UI...')
    subprocess.Popen(['streamlit', 'run', 'streamlit_app.py'])
    print('Streamlit UI launched. You can interact with charts and orders in the browser.')
except FileNotFoundError:
    print('Error: Streamlit is not installed. Please run pip install streamlit')

print('\nAll steps completed. The project is packaged, and Streamlit UI is running (if installed).')
