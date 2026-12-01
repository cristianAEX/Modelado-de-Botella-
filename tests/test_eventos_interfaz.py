from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))

import importlib.util
import os
from collections import defaultdict
from types import SimpleNamespace
from unittest.mock import patch
from aplicacion.disposicion_interfaz import disposicion_interfaz
from graficacion.cargar_obj import cargar_obj

@unittest.skipUnless(importlib.util.find_spec('pygame'),'pygame no instalado para la prueba de interfaz')
class TestEventos(unittest.TestCase):
    def test_mouse_tactil_y_teclado(self):
        with patch.dict(os.environ,{'SDL_VIDEODRIVER':'dummy','SDL_AUDIODRIVER':'dummy','PYGAME_HIDE_SUPPORT_PROMPT':'1'}):
            import pygame
            visor=importlib.import_module('aplicacion.bucle_interactivo')
            args=SimpleNamespace(ancho=80,alto=60,zoom=8,modo='gouraud',ejes='xyz',sin_iluminacion=False)
            d=disposicion_interfaz(720,660)
            puntos={b['accion']:(b['rect'][0]+b['rect'][2]/2,b['rect'][1]+b['rect'][3]/2) for b in d['botones']}
            lx,ly=puntos['luz']
            eventos=[[
                pygame.event.Event(pygame.MOUSEBUTTONDOWN,button=1,pos=puntos['modo:phong'],touch=False),
                pygame.event.Event(pygame.FINGERDOWN,finger_id=1,x=lx/720,y=ly/660),
                pygame.event.Event(pygame.MOUSEBUTTONDOWN,button=1,pos=(lx,ly),touch=True),
                pygame.event.Event(pygame.FINGERUP,finger_id=1)],
                [pygame.event.Event(pygame.MOUSEBUTTONDOWN,button=1,pos=puntos['animar'],touch=False),
                 pygame.event.Event(pygame.FINGERDOWN,finger_id=2,x=.4,y=.2),
                 pygame.event.Event(pygame.FINGERMOTION,finger_id=2,x=.5,y=.25),
                 pygame.event.Event(pygame.FINGERUP,finger_id=2),
                 pygame.event.Event(pygame.KEYDOWN,key=pygame.K_6),
                 pygame.event.Event(pygame.KEYDOWN,key=pygame.K_l),
                 pygame.event.Event(pygame.KEYDOWN,key=pygame.K_z)],
                [pygame.event.Event(pygame.QUIT)]]
            modelo=cargar_obj(Path(__file__).resolve().parents[1]/'assets/botella.obj')
            with patch.object(pygame.event,'get',side_effect=eventos), patch.object(pygame.key,'get_pressed',return_value=defaultdict(bool)), patch.object(visor,'renderizar',wraps=visor.renderizar) as dibujo:
                visor.bucle_interactivo(modelo,args)
            self.assertEqual(dibujo.call_count,2)
            estado=dibujo.call_args.args[1]
            self.assertEqual(estado['modo'],'blinn-phong')
            self.assertTrue(estado['iluminacion'])
            self.assertFalse(estado['auto'])
            self.assertFalse(estado['ejes'][2])
            self.assertGreater(estado['ang_y'],.5)
