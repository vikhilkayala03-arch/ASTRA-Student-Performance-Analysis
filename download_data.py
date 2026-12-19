"""Optional re-download of the pinned UCI source. Existing valid data is unchanged."""
from pathlib import Path
import hashlib
import io
import urllib.request
import zipfile

ROOT=Path(__file__).resolve().parent
HASHES={'student-mat.csv':'e47f9ee225e1ee6e69b7564e6dac7123e80b8486677fe111f351964cef5dec80',
        'student-por.csv':'a7594a11d7771c0efe1a740824e0e833da9c4cad07c39a9766a874575563fb3f'}

if __name__=='__main__':
    url='https://archive.ics.uci.edu/static/public/320/student+performance.zip'
    with urllib.request.urlopen(url,timeout=60) as response:
        archive=zipfile.ZipFile(io.BytesIO(response.read()))
    if 'student.zip' in archive.namelist():
        archive=zipfile.ZipFile(io.BytesIO(archive.read('student.zip')))
    # Validate all source bytes before writing anything. Never extract untrusted paths.
    files={name:archive.read(name) for name in HASHES}
    for name,content in files.items():
        if hashlib.sha256(content).hexdigest()!=HASHES[name]:
            raise ValueError(f'{name}: checksum differs from the delivered source. Review upstream changes manually.')
    directory=ROOT/'data/raw'
    directory.mkdir(parents=True,exist_ok=True)
    for name,content in files.items():
        destination=directory/name
        if destination.exists() and destination.read_bytes()!=content:
            raise ValueError(f'{name}: local file differs. Preserve and review it before replacing.')
    for name,content in files.items():
        (directory/name).write_bytes(content)
        print(name+': verified original SHA-256')
