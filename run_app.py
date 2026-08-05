import os
import subprocess
import sys
import webbrowser
import time

def main():
    root_dir = os.path.abspath(os.path.dirname(__file__))
    backend_dir = os.path.join(root_dir, 'Backend')
    frontend_dir = os.path.join(root_dir, 'Frontend')

    print("========================================================")
    print(" 🚀 STARTING STUDENT ATTENDANCE SYSTEM (SINGLE RUNNER)")
    print("========================================================")

    # Step 1: Ensure Frontend is built
    dist_dir = os.path.join(frontend_dir, 'dist')
    if not os.path.exists(dist_dir):
        print("\n[1/2] Building React Frontend UI bundle...")
        subprocess.run(['npm', 'run', 'build'], cwd=frontend_dir, shell=True, check=True)
    else:
        print("\n[1/2] React Frontend build bundle found ✓")

    # Step 2: Open Browser automatically after 2 seconds
    print("[2/2] Launching Unified Backend & Frontend Server on http://localhost:5000 ...")

    def open_browser():
        time.sleep(2)
        webbrowser.open('http://localhost:5000')

    import threading
    threading.Thread(target=open_browser, daemon=True).start()

    # Step 3: Run Flask App
    os.chdir(backend_dir)
    sys.path.insert(0, backend_dir)
    from app import create_app

    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=False)

if __name__ == '__main__':
    main()
