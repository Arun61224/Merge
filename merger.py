import os
import zipfile

# --- Configuration ---
SOURCE_DIR = 'files_to_merge'
OUTPUT_FILENAME = 'merged_data.txt'
ARCHIVE_FILENAME = 'compressed_archive.zip' 

def merge_and_compress_txt_files():
    """
    Merges all TXT files in a directory, deleting specific rows during the process,
    and then compresses the merged file.
    """
    
    output_path = os.path.join(SOURCE_DIR, OUTPUT_FILENAME)
    
    if not os.path.exists(SOURCE_DIR):
        print(f"❌ Folder '{SOURCE_DIR}' not found. Please create it and place your 50 TXT files inside.")
        return
        
    print(f"Searching for .txt files in: {SOURCE_DIR}...")
    # Get all .txt files and sort them numerically (e.g., Payment (1).txt before Payment (10).txt)
    txt_files = sorted([f for f in os.listdir(SOURCE_DIR) if f.endswith('.txt')])
    
    if not txt_files:
        print("❌ No .txt files found to merge. Please place your files in the folder.")
        return

    print(f"✅ Found {len(txt_files)} files. Starting merge with row modifications...")

    try:
        # Open the output file in write mode
        with open(output_path, 'w', encoding='utf-8') as outfile:
            
            # Use enumerate to get the file index
            for index, filename in enumerate(txt_files):
                file_path = os.path.join(SOURCE_DIR, filename)
                
                with open(file_path, 'r', encoding='utf-8') as infile:
                    
                    # Read all lines into a list
                    lines = infile.readlines()
                    
                    # --- ROW DELETION LOGIC ---
                    if index == 0:
                        # 1. For the FIRST file (index 0): Delete the second row (index 1)
                        # We keep row 0 (header), skip row 1, and keep all others.
                        lines_to_write = [lines[0]] + lines[2:]
                        print(f"   Processing First File: {filename} -> Deleted Row 2.")
                    else:
                        # 2. For ALL OTHER files: Delete the first two rows (index 0 and 1)
                        lines_to_write = lines[2:]
                        print(f"   Processing File #{index + 1}: {filename} -> Deleted Rows 1 and 2.")
                        
                    # Write the modified lines to the final merged file
                    outfile.writelines(lines_to_write)
        
        print(f"\n✅ All files successfully merged and modified into: {OUTPUT_FILENAME}")
        
    except Exception as e:
        print(f"\n❌ Error during merge: {e}")
        return

    # ----------------------------------------------------
    # --- Compression Logic (No Change Here) ---
    # ----------------------------------------------------
    
    print("\nStarting compression...")
    archive_path = os.path.join(os.getcwd(), ARCHIVE_FILENAME) 
    
    try:
        with zipfile.ZipFile(archive_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            zipf.write(output_path, arcname=OUTPUT_FILENAME)
        
        original_size_mb = os.path.getsize(output_path) / (1024 * 1024)
        compressed_size_mb = os.path.getsize(archive_path) / (1024 * 1024)
        
        print("---")
        print(f"✅ Compression Complete! ZIP file created.")
        print(f"Original Size: {original_size_mb:.2f} MB")
        print(f"Compressed Size: {compressed_size_mb:.2f} MB")
        print(f"Output ZIP file: {ARCHIVE_FILENAME}")
        print("---")
        
    except Exception as e:
        print(f"\n❌ Error during compression: {e}")

# --- Run the function ---
if __name__ == "__main__":
    merge_and_compress_txt_files()