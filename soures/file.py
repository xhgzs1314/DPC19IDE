# type:ignore  #文件库
class package_file_i():
    def __init__(self):
        pass
    def encrypt_file(self,file_path, out_path,keys,ivs): #加密文件v2
        key  = bytes(keys, encoding='utf-8')
        iv = bytes(ivs, encoding='utf-8').ljust(16, b'\x00')
        with open(file_path, 'rb') as f:
            file_data = f.read()
        p = padder.update(file_data) + padder.finalize()
        cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
        encryptor = cipher.encryptor()
        encrypted = encryptor.update(p) + encryptor.finalize()
        with open(out_path, 'wb') as f:
            f.write(encrypted)


    def decrypt_file(self,file_path, out_path,keys,ivs):#解密文件v2
        key = bytes(keys, encoding='utf-8')
        iv = bytes(ivs, encoding='utf-8').ljust(16, b'\x00')
        with open(file_path, 'rb') as f:
            encrypted_data = f.read()
        cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
        decryptor = cipher.decryptor()
        decrypted_padded = decryptor.update(encrypted_data) + decryptor.finalize()
        unpadded = unpadder.update(decrypted_padded) + unpadder.finalize()
        with open(out_path, 'wb') as f:
            f.write(unpadded)
    def file_encrypt_v1(self,filepath_get):
        with open(filepath_get, 'rb') as file: # type: ignore
            data = file.read()
        source = base64.b64encode(data).decode()
        result = ''
        for i in source:
            if ord(i) in range(97, 123) or ord(i) in range(65, 91): 
                result += chr(ord(i)+5)
            else:
                result += i
        os.remove(filepath_get)  
        with open(filepath_get, 'w') as file:  
            file.write(result)
        prinfq("加密成功")
    def file_decrypt_v1(self,filepath_get):
        with open(filepath_get, 'r') as file:
            data = file.read()
        result = ''
        for i in data:
            if ord(i) in range(102, 128) or ord(i) in range(70, 96): 
                result += chr(ord(i) - 5)
            else:
                result += i
        result = base64.b64decode(result)
        os.remove(filepath_get)
        with open(filepath_get.replace('.enc', ''), 'wb') as file:
            file.write(result)
        prinfq("解密成功")