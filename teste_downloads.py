import os
import shutil
pasta = r'C:\Users\User\Downloads'

pasta_pdf = os.path.join(pasta, 'PDF')
pasta_img = os.path.join(pasta, 'Imagem')
pasta_zip = os.path.join(pasta, 'Zip')

os.makedirs(pasta_pdf, exist_ok=True)
os.makedirs(pasta_img, exist_ok=True)
os.makedirs(pasta_zip, exist_ok=True)

arquivos = os.listdir(pasta)
movidos = 0

for nome in arquivos:
    caminho_completo = os.path.join(pasta, nome)

    if not os.path.isfile(caminho_completo):
        continue

    nome_lower = nome.lower()

    if nome_lower.endswith('.pdf'):
        print(f'Movendo PDF: {nome}')
        shutil.move(caminho_completo, pasta_pdf)
        movidos += 1

    elif nome_lower.endswith(('.jpg', '.jpeg', '.png', '.webp')):
        print(f'Movendo imagem: {nome}')
        shutil.move(caminho_completo, pasta_img)
        movidos += 1
    
    elif nome_lower.endswith(('.zip' , '.rar' , '.7z')):
        print(f'Movendo compactados: {nome}')
        shutil.move(caminho_completo, pasta_zip)
        movidos += 1
print(f"Pronto! Total de arquivos movidos: {movidos}")
