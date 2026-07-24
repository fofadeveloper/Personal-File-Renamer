from pathlib import Path


def get_files(folder: Path) -> list[Path]:
    """Return all files inside the given folder."""
    return [item for item in folder.iterdir() if item.is_file()]

def rename_files(folder: Path, prefix: str = 'file') -> None:
    """Rename files in the folder using a numbered pattern."""
    files = get_files(folder)

    if not files:
        print('No files found in the selected folder.')
        return

    files.sort()

    for index, file_path in enumerate(files, start=1):
        new_name = f'{prefix}_{index:03d}{file_path.suffix}'
        new_file_path = file_path.parent / new_name

        file_path.rename(new_file_path)
        print(f'Renamed: {file_path.name} -> {new_name}')

def main() -> None:
    print('=== Personal File Renamer v1 ===')
    folder_input = input('Enter folder path: ').strip()

    if not folder_input:
        print('Error: folder path cannot be empty.')
        return

    folder = Path(folder_input)

    if not folder.exists():
        print('Error: path does not exist.')
        return

    if not folder.is_dir():
        print('Error: the given path is not a folder.')
        return

    prefix = input('Enter filename prefix (default: file): ').strip()
    if not prefix:
        prefix = 'file'

    rename_files(folder, prefix)


if __name__ == '__main__':
    main()
