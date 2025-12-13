# python
import os.path
from pathlib import Path
import datetime

class FileHandler:
    def __init__(self):
        print("Init fileHandler")
        # compute project root (two levels up from this file: src/)
        self.project_root = Path(__file__).resolve().parents[2]
        self.files_dir = self.project_root / "resource" / "files"
        self.files_dir.mkdir(parents=True, exist_ok=True)

    def write_to_file(self, prefix: str = "Sample"):
        filename = f"{prefix}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        full_path = self.files_dir / filename
        content = input("Enter content to write to the file: ")
        print("Writing to file:", full_path)
        try:
            full_path.write_text(content, encoding="utf-8")
        except OSError as e:
            print(f"Failed to write file: {e}")
        else:
            print("File written successfully.")

    def read_all_files(self):
        try:
            for entry in sorted(self.files_dir.iterdir()):
                if entry.is_file():
                    print(f"Reading file: {entry}")
                    try:
                        with entry.open("r", encoding="utf-8") as fh:
                            lines = fh.readlines()
                        print("Content:")
                        for ln in lines:
                            print(ln.rstrip("\n"))
                        print("-" * 40)
                    except OSError as e:
                        print(f"Failed to read {entry}: {e}")
        except OSError as e:
            print(f"Failed to list files: {e}")
        else:
            print("All files read successfully.")

    def read_files(self, name: str):
        try:
            for entry in sorted(self.files_dir.iterdir()):
                if entry.is_file() and name in entry.name:
                    print(f"Reading file: {entry}")
                    try:
                        with entry.open("r", encoding="utf-8") as fh:
                            lines = fh.read().splitlines()
                            for ln in lines:
                                print(ln.rstrip("\n"))
                        print("-" * 40)
                    except OSError as e:
                        print(f"Failed to read {entry}: {e}")
                    print(f"{name} read successfully.")
                    return
            print(f"No file named {name} found.")
        except OSError as e:
            print(f"Failed to list files: {e}")

    @staticmethod
    def _format_size(size: int) -> str:
        """Return human-friendly file size for `size` in bytes."""
        for unit in ("B", "KB", "MB", "GB", "TB"):
            if size < 1024.0 or unit == "TB":
                return f"{size:3.1f} {unit}"
            size /= 1024.0
        return f"{size:.1f} TB"

    def get_files_metadata(self) -> list:
        """
        Return a list of dicts with metadata for files in self.files_dir.
        Each dict contains: name, path, size, size_human, created, modified, accessed, mode.
        """
        records = []
        try:
            for entry in sorted(self.files_dir.iterdir()):
                if not entry.is_file():
                    continue
                try:
                    st = entry.stat()
                    records.append({
                        "name": entry.name,
                        "path": str(entry.resolve()),
                        "size": st.st_size,
                        "size_human": FileHandler._format_size(st.st_size),
                        "created": datetime.datetime.fromtimestamp(st.st_ctime).strftime("%Y-%m-%d %H:%M:%S"),
                        "modified": datetime.datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M:%S"),
                        "accessed": datetime.datetime.fromtimestamp(st.st_atime).strftime("%Y-%m-%d %H:%M:%S"),
                        "mode": oct(st.st_mode & 0o777),
                    })
                except OSError as e:
                    print(f"Failed to stat {entry.name}: {e}")
        except OSError as e:
            print(f"Failed to list files: {e}")
        return records

    def print_files_metadata_table(self) -> None:
        """
        Pretty-print file metadata as a table to stdout and write it once to `file_metadata.txt`.
        """
        rows = self.get_files_metadata()
        if not rows:
            print("No files found.")
            return

        headers = ["Name", "Size", "Created", "Modified", "Mode"]
        cols = [
            [r["name"] for r in rows],
            [r["size_human"] for r in rows],
            [r["created"] for r in rows],
            [r["modified"] for r in rows],
            [r["mode"] for r in rows],
        ]

        # compute column widths
        widths = []
        for hdr, col in zip(headers, cols):
            max_col = max((len(str(v)) for v in col), default=0)
            widths.append(max(len(hdr), max_col))

        # header and separator
        header_line = " | ".join(hdr.ljust(w) for hdr, w in zip(headers, widths))
        sep_line = "-+-".join("-" * w for w in widths)

        # build all lines
        lines = [header_line, sep_line]
        for i in range(len(rows)):
            line = " | ".join(str(cols[c][i]).ljust(widths[c]) for c in range(len(cols)))
            lines.append(line)

        table_text = "\n".join(lines) + "\n"

        # print once
        print(table_text)

        # write once to file
        full_path = self.files_dir / "file_metadata.txt"
        try:
            if os.path.exists(full_path):
                os.remove(full_path)
            full_path.open("a", encoding="utf-8").write(table_text)
        except OSError as e:
            print(f"Failed to write file: {e}")



# Module-level wrappers for backward compatibility
def write_to_file(name: str = "Sample"):
    FileHandler().write_to_file(name)

def read_all_files():
    FileHandler().read_all_files()

def read_files(name: str):
    FileHandler().read_files(name)

def get_files_metadata() -> list:
    return FileHandler().get_files_metadata()

def print_files_metadata_table() -> None:
    FileHandler().print_files_metadata_table()
