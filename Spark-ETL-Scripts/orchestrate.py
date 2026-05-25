import sys
import os
import time

def run_script(script_name):
    print("=" * 65)
    print(f"🚀 [NovaLakehouse-ETL] Running Stage: {script_name}")
    print("=" * 65)
    start_time = time.time()
    try:
        # Prepare a clean global namespace with __name__ set to __main__
        global_ns = {"__name__": "__main__"}
        
        # Ensure the current directory is at the front of sys.path for modules to resolve
        script_dir = os.path.dirname(os.path.abspath(__file__))
        if script_dir not in sys.path:
            sys.path.insert(0, script_dir)
            
        # Change workspace directory to script_dir to align resource paths
        old_cwd = os.getcwd()
        os.chdir(script_dir)
        
        with open(script_name, 'r') as f:
            code = compile(f.read(), script_name, 'exec')
            exec(code, global_ns)
            
        # Restore CWD
        os.chdir(old_cwd)
        
        elapsed = time.time() - start_time
        print(f"✅ [NovaLakehouse-ETL] Completed {script_name} in {elapsed:.2f}s\n")
    except Exception as e:
        print(f"❌ [NovaLakehouse-ETL] Failed during {script_name} execution!")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    print("=================================================================")
    print("🌟 STARTING NOVALAKEHOUSE-ETL UNIFIED PIPELINE ORCHESTRATOR 🌟")
    print("=================================================================\n")
    pipeline_start = time.time()
    
    # Sequence of pipeline scripts
    pipeline_stages = [
        "Bronze_Data_Layer.py",
        "Silver_Data_Layer.py",
        "gold_DWH.py",
        "gold_Business_logic.py"
    ]
    
    for stage in pipeline_stages:
        run_script(stage)
        
    total_elapsed = time.time() - pipeline_start
    print("=" * 65)
    print(f"🎉 SUCCESS: NovaLakehouse-ETL pipeline finished in {total_elapsed:.2f}s! 🎉")
    print("=" * 65)
