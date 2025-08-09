import os
import shutil
import subprocess

config = {
    'shader': 'shaders',
    'font': 'assets/Fonts',
    'config': 'config',
    'assets': 'assets',
    'gl_lib': 'glfw3.dll',
    'exe_name': 'Engine',
    'folder_name': 'My Game',
    'path': 'C:/Users/Admin/Desktop'
}


class EngineBuilder:
    def __init__(self):
        self.config = config
        self.exe_name = config['exe_name']
        self.folder_name = config['folder_name']

    def copy_folder(self, src, dest):
        if os.path.exists(dest):
            shutil.rmtree(dest)
        shutil.copytree(src, dest)

    def delete_folder(self, path):
        if os.path.exists(path):
            shutil.rmtree(path)

    def build_executable(self):
        build_cmd = (
            f'pyinstaller --onefile --add-data "{self.config["gl_lib"]};gl_lib" '
            f'--add-data "config/config.ini;config" {self.exe_name}.py && '
            'rmdir /s /q build && '
            f'del {self.exe_name}.spec && '
            'mkdir temp_dist && '
            'xcopy config temp_dist\\config /E /I && '
            'xcopy Font temp_dist\\Font /E /I && '
            'xcopy shaders temp_dist\\shaders /E /I && '
            'xcopy assets temp_dist\\assets /E /I && '
            f'rmdir /s /q "{self.config["path"]}\\{self.folder_name}" && '
            f'rename dist "{self.folder_name}" && '
            f'move "{self.folder_name}" "{self.config["path"]}" && '
            'echo Build complete!'
        )

        with open("build_script.bat", "w") as f:
            f.write(build_cmd)

        subprocess.Popen(
            ["cmd.exe", "/k", build_cmd],
            creationflags=subprocess.CREATE_NEW_CONSOLE
        )

    def cleanup(self):
        self.delete_folder('build')
        try:
            os.remove(f'{self.exe_name}.spec')
        except:
            pass

    def copy_assets(self):
        self.copy_folder(self.config['config'], 'dist/config')
        self.copy_folder(self.config['font'], 'dist/Font')
        self.copy_folder(self.config['shader'], 'dist/shaders')
        self.copy_folder(self.config['assets'], 'dist/assets')

    def rename_dist_folder(self):
        os.rename('dist', self.folder_name)

    def move_folder(self):
        self.delete_folder(self.config['path'] +
                           "/" + self.config['folder_name'])
        shutil.move(self.folder_name, self.config['path'])

    def open_executable(self):
        exe_path = f'{self.config["path"]}/{self.folder_name}/{self.exe_name}.exe'
        subprocess.run([exe_path])

    def build(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        self.build_executable()
        self.cleanup()
        self.copy_assets()
        self.rename_dist_folder()
        self.move_folder()

    def run(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        self.build_executable()
        self.cleanup()
        self.copy_assets()
        self.rename_dist_folder()
        self.move_folder()

        print(f'Run the executable file in the {self.folder_name} folder')
        print(
            f'Open at: {self.config["path"]}/{self.folder_name}/{self.exe_name}.exe')

        self.open_executable()
