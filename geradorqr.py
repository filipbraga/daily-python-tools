

import qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import RoundedModuleDrawer

# Configuração do objeto QR Code
qr = qrcode.QRCode(
    version=1,  # Controla o tamanho (1 é o menor, vai até 40)
    error_correction=qrcode.constants.ERROR_CORRECT_H, # Alta correção de erro
    box_size=10, # Tamanho de cada "quadradinho" (pixels)
    border=4,    # Espessura da borda (mínimo padrão é 4)
)

# Adicionando os dados
qr.add_data('https://www.exemplo.com.br')
qr.make(fit=True)

# Criando a imagem com cores personalizadas
# fill_color = cor do QR Code | back_color = cor do fundo
imagem = qr.make_image(fill_color="darkblue", back_color="white")

imagem.save("meu_qrcode_personalizado.png")
print("QR Code personalizado salvo!")