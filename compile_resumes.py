#!/usr/bin/env python3
"""
Resume LaTeX to PDF Compiler
Compiles all .tex files from Input folder to PDFs in Output folder
"""

import os
import subprocess
import shutil
from pathlib import Path

def compile_tex_to_pdf(tex_file, output_dir):
    """
    Compile a single .tex file to PDF using pdflatex
    
    Args:
        tex_file (Path): Path to the .tex file
        output_dir (Path): Directory to save the output PDF
    
    Returns:
        bool: True if compilation succeeded, False otherwise
    """
    print(f"\nCompiling: {tex_file.name}")
    print("-" * 50)
    
    try:
        # Run pdflatex twice (for references to resolve properly)
        for run in range(1, 3):
            print(f"  Run {run}/2...")
            result = subprocess.run(
                ['pdflatex', '-interaction=nonstopmode', '-output-directory', str(tex_file.parent), str(tex_file.name)],
                cwd=tex_file.parent,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.returncode != 0:
                print(f"  ❌ Error during compilation (run {run}):")
                print(result.stdout[-500:] if len(result.stdout) > 500 else result.stdout)
                return False
        
        # Move the PDF to Output folder
        pdf_file = tex_file.with_suffix('.pdf')
        if pdf_file.exists():
            output_pdf = output_dir / pdf_file.name
            shutil.move(str(pdf_file), str(output_pdf))
            print(f"  ✓ Success! PDF saved to: {output_pdf}")
            
            # Clean up auxiliary files
            cleanup_extensions = ['.aux', '.log', '.out']
            for ext in cleanup_extensions:
                aux_file = tex_file.with_suffix(ext)
                if aux_file.exists():
                    aux_file.unlink()
            
            return True
        else:
            print(f"  ❌ PDF file not generated")
            return False
            
    except subprocess.TimeoutExpired:
        print(f"  ❌ Compilation timed out")
        return False
    except Exception as e:
        print(f"  ❌ Unexpected error: {e}")
        return False

def main():
    """Main function to compile all resume .tex files"""
    # Define directories
    script_dir = Path(__file__).parent
    input_dir = script_dir / 'Input'
    output_dir = script_dir / 'Output'
    
    # Create Output directory if it doesn't exist
    output_dir.mkdir(exist_ok=True)
    
    print("=" * 50)
    print("Resume LaTeX to PDF Compiler")
    print("=" * 50)
    
    # Check if Input directory exists
    if not input_dir.exists():
        print(f"\n❌ Error: Input directory not found: {input_dir}")
        return
    
    # Find all .tex files in Input directory
    # tex_files = list(input_dir.glob('*.tex'))
    
    target_files = [
        "Siddhant_jaiswal_AI_Engineer.tex",
        "Siddhant_jaiswal_BackendDeveloper.tex",
        "Siddhant_jaiswal_Full_Stack.tex"
    ]

    tex_files = []
    for f in target_files:
        p = input_dir / f
        if p.exists():
            tex_files.append(p)
        else:
            print(f"Warning: File not found: {f}")
    
    if not tex_files:
        print(f"\n❌ No target .tex files found in: {input_dir}")
        return
    
    print(f"\nFound {len(tex_files)} .tex file(s) to compile")
    
    # Compile each .tex file
    success_count = 0
    failed_count = 0
    
    for tex_file in tex_files:
        if compile_tex_to_pdf(tex_file, output_dir):
            success_count += 1
        else:
            failed_count += 1
    
    # Print summary
    print("\n" + "=" * 50)
    print("Compilation Summary")
    print("=" * 50)
    print(f"✓ Successful: {success_count}")
    print(f"❌ Failed: {failed_count}")
    print(f"\nOutput directory: {output_dir}")
    print("=" * 50)

if __name__ == "__main__":
    main()
