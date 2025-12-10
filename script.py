import os
import zipfile

def create_clean_zip(root_dir='.', zip_name='clean_project.zip'):
    excludes_patterns = ['venv', 'env', 'node_modules', '__pycache__', 'dist', 'build', '.git', 'htmlcov', 'reports', 'site-packages', 'torch', 'mypy_cache', 'legacy', 'extensions', 'internal', 'diagnostics', 'jit', 'fx', 'distributed']
    includes_exts = ['.py', '.txt', '.json', '.yaml', '.yml', '.md', '.ini', '.cfg']
    includes_files = ['requirements.txt', 'setup.py', 'pyproject.toml', 'Dockerfile', 'docker-compose.yml', 'Makefile', '.gitignore', '.env.example']

    with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(root_dir):
            dirs[:] = [d for d in dirs if not any(ex in d.lower() for ex in excludes_patterns)]
            for file in files:
                rel_path = os.path.relpath(os.path.join(root, file), root_dir)
                if any(ex in rel_path.lower() for ex in excludes_patterns):
                    print(f'Skipped: {rel_path}')
                    continue
                if (any(file.endswith(ext) for ext in includes_exts) or any(name in file for name in includes_files)):
                    zf.write(os.path.join(root, file), rel_path)
                    print(f'Added: {rel_path}')

    print(f'\nZIP gotowy: {zip_name}')
    os.system(f'unzip -l {zip_name} | wc -l')
    os.system(f'unzip -l {zip_name} | grep -i "cache|torch|mypy|legacy|extensions" || echo "Czysto!"')

create_clean_zip()
