from pathlib import Path
find_dir = Path("/home/jamal012004/projects/python/python projects/dummy files")
extension_map = {
'.txt': 'Documents',
'.pdf': 'Documents',
'.jpg': 'Images',
'.png': 'Images'
}

for file in find_dir.iterdir():
 if file.is_file():
  ext = file.suffix
  if ext in extension_map:
   folder_name = extension_map[ext]
   target_folder = find_dir / folder_name ## moves new folder to directory
   target_folder.mkdir(exist_ok=True) ## exist_ok=True just stops programme from crashing if folder already exists
   file.rename(target_folder / file.name)
   print(f'Moved {file.name} to {folder_name}')
   print(file.name, file.is_file()) 
  
