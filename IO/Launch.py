import subprocess

config = {
    'shader': 'shaders',
    'font': 'Font',
    'config': 'config',
    'assets': 'assets',
    'gl_lib': 'glfw3.dll',
    'exe_name': 'Engine',
    'folder_name': 'My Game',
    'path': 'C:/Users/Admin/Desktop'
}

folder_name = config['folder_name']
exe_name = config['exe_name']
path = config['path']

print('Run tool.')

subprocess.run([f'{path}/{folder_name}/{exe_name}.exe'])
