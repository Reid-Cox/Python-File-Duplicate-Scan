# Duplicate File Scanner

## Overview

The **Duplicate File Scanner** is a Python script that recursively scans a directory and identifies duplicate or near-duplicate files. Files are compared based on:

- File name  
- File extension  
- File contents (MD5 hash)  
- Case sensitivity differences in file names  

The results are written to a timestamped **CSV report**, making it easy to review and analyze duplicate files across a directory tree.

---

## Features

- Recursive directory traversal  
- File metadata extraction (name, path, extension, hash)  
- Content-based duplicate detection using MD5 hashing  
- Detection of renamed duplicates and case-only filename differences  
- CSV output with clear duplicate categorization  

---

## How It Works

### 1. Directory Traversal

The script begins at a user-defined root directory and recursively walks through all subdirectories (excluding `.git`). Each file encountered is processed individually.

---

### 2. File Metadata Collection

For each file, the script collects:
- File name  
- File path  
- File extension  
- MD5 hash of the file contents  

This information is stored in a `File_Information` object.

---

### 3. File Grouping

Files are grouped by **file extension** using a nested data structure. Grouping by extension reduces unnecessary comparisons between unrelated file types.

---

### 4. Duplicate Detection

Within each file extension group, files are compared to detect the following duplicate scenarios:

- Same file name, different contents  
- Different file names, same contents  
- Same file name and same contents  
- Same file name with different case, same contents  
- Same file name with different case, different contents  

Detected duplicates are grouped together and labeled with a descriptive reason.

---

### 5. Output Generation

The script generates a CSV file named using the timestamp of the scan, for example:


#### CSV Columns

| Column Name | Description |
|------------|------------|
| Type of Duplicate | Description of the duplicate condition |
| File Name | Name of the file |
| File Hash | MD5 hash of the file contents |
| File Path | Full file path |

Each duplicate group is followed by a summary row indicating the total number of duplicates found.

---

## Script Structure

### Main Classes

- **`File_Information`**  
  Stores metadata and computes the MD5 hash for a file.

- **`Walk_Directory`**  
  Recursively scans directories and collects file data.

- **`File_Value_Array`**  
  Organizes files into nested arrays grouped by extension.

- **`File_Dulpicates`**  
  Represents a group of detected duplicate files.

- **`Sort_Duplicates`**  
  Performs duplicate comparisons and categorization.

- **`Build_Output_File`**  
  Handles CSV file creation and writing.

---

## Efficiency Analysis

### Time Complexity

Let:
- **N** = total number of files  
- **M** = average number of files per extension  
- **S** = average file size  

| Operation | Complexity |
|----------|------------|
| Directory traversal | O(N) |
| Hash computation | O(∑S) |
| Duplicate comparison (worst case) | O(N²) |

> Hash computation is the most expensive operation due to full file reads.

---

### Space Complexity

- File metadata and hash storage: **O(N)**  
- Duplicate grouping structures: **O(N)**  

Total space complexity is **linear** with respect to the number of files.

---

## Limitations

- All files are hashed eagerly, even if duplicates are unlikely  
- Duplicate comparison can degrade to quadratic time  
- Custom data structures replicate built-in dictionary functionality  
- CSV file is reopened for each write operation  

---

## Suggested Improvements

- Group files by **file size** before hashing  
- Use dictionaries (`dict` / `defaultdict`) for grouping  
- Hash files lazily only when needed  
- Batch CSV writes for better performance  
- Replace MD5 with SHA-256 for improved robustness  

---

## Usage

1. Update the directory path in the script:
   ```python
   path = r'C:\path\to\directory'
