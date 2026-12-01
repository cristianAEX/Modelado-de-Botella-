"""Ajuste proporcional con márgenes; evita estirar la botella al redimensionar."""


def ajustar_imagen(ancho, alto, vista):
    x,y,w,h = vista
    factor = min(w/ancho,h/alto)
    nw,nh = max(1,int(ancho*factor)),max(1,int(alto*factor))
    return x+(w-nw)//2,y+(h-nh)//2,nw,nh
