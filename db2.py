import os
import tempfile

import pyzipper
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from config import PACKAGE_AES_KEY, PACKAGE_ZIP_PASSWORD

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def encrypt_file_content(file_content, key):
    iv = os.urandom(16)
    cipher = Cipher(algorithms.AES(key.encode()), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    padder = padding.PKCS7(algorithms.AES.block_size).padder()
    padded_data = padder.update(file_content) + padder.finalize()
    encrypted_data = iv + encryptor.update(padded_data) + encryptor.finalize()
    return encrypted_data


def encrypt_the_zip(zip_path, password, folder_path):
    with pyzipper.AESZipFile(zip_path, 'w', compression=pyzipper.ZIP_DEFLATED, encryption=pyzipper.WZ_AES) as zipf:
        zipf.setpassword(password.encode())
        for root, dirs, files in os.walk(folder_path):
            for file in files:
                file_path = os.path.join(root, file)
                if file_path.endswith('.py'):
                    with open(file_path, 'rb') as f:
                        file_content = f.read()
                    encrypted_content = encrypt_file_content(file_content, PACKAGE_AES_KEY)
                    with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
                        tmp_file.write(encrypted_content)
                        tmp_path = tmp_file.name
                    arcname = os.path.splitext(os.path.relpath(file_path, folder_path))[0] + '.dpc'
                    zipf.write(tmp_path, arcname=arcname)
                    os.remove(tmp_path)
                else:
                    arcname = os.path.relpath(file_path, folder_path)
                    zipf.write(file_path, arcname=arcname)
        print("文件夹 '{}' 中的文件已加密并打包到 '{}'".format(folder_path, zip_path))


if __name__ == '__main__':
    encrypt_the_zip(
        os.path.join(BASE_DIR, 'package.dpc'),
        PACKAGE_ZIP_PASSWORD,
        os.path.join(BASE_DIR, 'soures'),
    )
