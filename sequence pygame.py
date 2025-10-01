import pygame as py
from sys import exit

class Cards(py.sprite.Sprite):
    pass

py.init()
screen = py.display.set_mode((1020,600))
clock = py.time.Clock()
text = py.font.Font(None,50)

logo = py.image.load("C:/Sequence game DT project/Graphics Assets/Logo/Logo.jpg").convert_alpha()
play = text.render("Play", False, "Blue").convert()
welcome = text.render("Welcome to Sequence", False,"Green").convert()
back = text.render("Return", False,"Black").convert()
game_bg = py.Surface((1020,600))
game_bg.fill("Gray")
main_bg = py.Surface((1020,600))
main_bg.fill("Black")

logo_rect = logo.get_rect(center = (510,300))
play_rect = play.get_rect(center = (510,400))
welcome_rect = welcome.get_rect(center = (510,400))
back_rect = back.get_rect(topleft = (0,0))
game_bg_rect = game_bg.get_rect(center =(510,300))
main_bg_rect = main_bg.get_rect(center =(510,300))

Main_menu = True
Game = False

while True:
    for event in py.event.get():
        if event.type == py.QUIT:
            py.quit()
            exit()
    #display
    if Game:
        screen.blit(game_bg,game_bg_rect)
        screen.blit(welcome,welcome_rect)
        screen.blit(back,back_rect)

    if Main_menu:
        screen.blit(main_bg,main_bg_rect)
        screen.blit(logo,logo_rect)
        screen.blit(play,play_rect)

    #mouse inputs
    if event.type == py.MOUSEBUTTONDOWN:
            mouse = py.mouse.get_pos()
            if play_rect.collidepoint(mouse):
                Game = True
                Main_menu = False
            if back_rect.collidepoint(mouse):
                Game = False
                Main_menu = True
    
    py.display.update()
    clock.tick(60)

