#!/usr/bin/env python3
"""
================================================================================
2DESX-dyn Test File Generator (Safe Big-Data Stream)
================================================================================
Generates reproducible large-scale files (alphanumeric string text or pure binary bytes)
of accurate sizing (MB/GB) with zero memory overhead. Perfect for testing physical 
encryption performance benchmarks.
"""

import sys
import os
import random
import string
import time

def print_banner():
    print("=" * 70)
    print("   2DESX-dyn Big File Generator (Large Text/Binary)")
    print("=" * 70)
    print(" This script generates extremely large random files for testing")
    print(" encryption throughput. Runs entirely in safe streamed chunks.")
    print("=" * 70)

def generate_file(filepath, size_bytes, content_type="text"):
    chunk_size = 1024 * 1024  # 1 MB chunk buffer
    bytes_written = 0
    t_start = time.time()
    
    # Selection pool for character sets
    ascii_pool = string.ascii_letters + string.digits + " \n\t"
    ascii_bytes = ascii_pool.encode('ascii')
    
    print(f"\n[Running] Creating file: '{filepath}'...")
    print(f"Target size: {size_bytes / (1024*1024):.2f} MB ({size_bytes:,} bytes)")
    
    try:
        with open(filepath, 'wb') as f:
            while bytes_written < size_bytes:
                remaining = size_bytes - bytes_written
                current_chunk_size = min(chunk_size, remaining)
                
                if content_type == "text":
                    # Dynamic random characters
                    chunk = bytes(random.choices(ascii_bytes, k=current_chunk_size))
                else:
                    # Pure cryptographic binary random bytes
                    chunk = os.urandom(current_chunk_size)
                
                f.write(chunk)
                bytes_written += len(chunk)
                
                # Print interactive progress
                percent = (bytes_written / size_bytes) * 100
                sys.stdout.write(f"\rProgress: {percent:6.2f}% | {bytes_written / (1024*1024):,.1f} / {size_bytes / (1024*1024):,.1f} MB completed")
                sys.stdout.flush()
                
        t_end = time.time()
        elapsed = t_end - t_start
        speed = (size_bytes / (1024 * 1024)) / elapsed if elapsed > 0 else 0
        print(f"\n\n[SUCCESS] File saved successfully!")
        print(f" -> Local path: {os.path.abspath(filepath)}")
        print(f" -> Finished in: {elapsed:.3f} seconds")
        print(f" -> Generation Speed: {speed:.2f} MB/s")
        print("=" * 70)
    except Exception as e:
        print(f"\n[ERROR] Failed to write file: {e}")

def main():
    print_banner()
    
    # Prompt for file size
    while True:
        try:
            size_input = input("Enter size value (e.g., 5, 250, 1.2): ").strip()
            size_val = float(size_input)
            if size_val <= 0:
                print("Size must be greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid number. Please enter a valid decimal value.")
            
    # Prompt for unit
    while True:
        unit = input("Enter unit (MB or GB): ").strip().upper()
        if unit in ["MB", "GB"]:
            break
        print("Invalid unit. Please enter either MB or GB.")
        
    size_bytes = int(size_val * 1024 * 1024) if unit == "MB" else int(size_val * 1024 * 1024 * 1024)
    
    # Prompt for content type
    while True:
        mode = input("Enter content type ('text' for alphanumeric string, 'bin' for pure binary bytes): ").strip().lower()
        if mode in ["text", "bin"]:
            break
        print("Invalid type. Please enter 'text' or 'bin'.")
        
    # Prompt for output path
    default_name = f"dummy_{size_input}{unit.lower()}.txt" if mode == "text" else f"dummy_{size_input}{unit.lower()}.bin"
    filepath = input(f"Enter target filename [default: {default_name}]: ").strip()
    if not filepath:
        filepath = default_name
        
    generate_file(filepath, size_bytes, mode)
    
    # Prevent command screen closing immediately on Windows double-click
    input("\nPress ENTER to close...")

if __name__ == "__main__":
    main()