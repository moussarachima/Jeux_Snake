# Créé par mouss, le 26/02/2025 en Python 3.7

import pygame, sys, random, os  # sys = module qui donne accès à de nombreuses fonctionnalités du système
from pygame.math import Vector2

class SNAKE:
    def __init__(self):
        self.color = 'blue' #Couleur par défaut
        self.body = [Vector2(5,10), Vector2(4,10), Vector2(3,10)] #position de départ  #body: partir réelle qui contient tous les blocs
        self.direction = Vector2(0, 0)
        self.new_block = False
        self.crunch_sound = pygame.mixer.Sound('crunch.wav')

        self.load_sprites() # Chargement initial des sprites

        self.head_up = pygame.image.load('head_up_blue.png').convert_alpha() #SNAKE bleu
        self.head_down = pygame.image.load('head_down_blue.png').convert_alpha()
        self.head_right = pygame.image.load('head_right_blue.png').convert_alpha()
        self.head_left = pygame.image.load('head_left_blue.png').convert_alpha()

        self.tail_up = pygame.image.load('tail_up_blue.png').convert_alpha()
        self.tail_down = pygame.image.load('tail_down_blue.png').convert_alpha()
        self.tail_right = pygame.image.load('tail_right_blue.png').convert_alpha()
        self.tail_left = pygame.image.load('tail_left_blue.png').convert_alpha()

        self.body_vertical = pygame.image.load('body_vertical_blue.png').convert_alpha()
        self.body_horizontal = pygame.image.load('body_horizontal_blue.png').convert_alpha()

        self.body_tr = pygame.image.load('body_tr_blue.png').convert_alpha()
        self.body_tl = pygame.image.load('body_tl_blue.png').convert_alpha()
        self.body_br = pygame.image.load('body_br_blue.png').convert_alpha()
        self.body_bl = pygame.image.load('body_bl_blue.png').convert_alpha()


        self.head_up_green = pygame.image.load('head_up_green.png').convert_alpha() #SNAKE VERT
        self.head_down_green = pygame.image.load('head_down_green.png').convert_alpha()
        self.head_right_green = pygame.image.load('head_right_green.png').convert_alpha()
        self.head_left_green = pygame.image.load('head_left_green.png').convert_alpha()

        self.tail_up_green = pygame.image.load('tail_up_green.png').convert_alpha()
        self.tail_down_green = pygame.image.load('tail_down_green.png').convert_alpha()
        self.tail_right_green = pygame.image.load('tail_right_green.png').convert_alpha()
        self.tail_left_green = pygame.image.load('tail_left_green.png').convert_alpha()

        self.body_vertical_green = pygame.image.load('body_vertical_green.png').convert_alpha()
        self.body_horizontal_green = pygame.image.load('body_horizontal_green.png').convert_alpha()

        self.body_tr_green = pygame.image.load('body_tr_green.png').convert_alpha()
        self.body_tl_green = pygame.image.load('body_tl_green.png').convert_alpha()
        self.body_br_green = pygame.image.load('body_br_green.png').convert_alpha()
        self.body_bl_green = pygame.image.load('body_bl_green.png').convert_alpha()

        self.head_up_jaune = pygame.image.load('head_up_jaune.png').convert_alpha() #SNAKE Jaune
        self.head_down_jaune = pygame.image.load('head_down_jaune.png').convert_alpha()
        self.head_right_jaune = pygame.image.load('head_right_jaune.png').convert_alpha()
        self.head_left_jaune = pygame.image.load('head_left_jaune.png').convert_alpha()

        self.tail_up_jaune = pygame.image.load('tail_up_jaune.png').convert_alpha()
        self.tail_down_jaune = pygame.image.load('tail_down_jaune.png').convert_alpha()
        self.tail_right_jaune = pygame.image.load('tail_right_jaune.png').convert_alpha()
        self.tail_left_jaune = pygame.image.load('tail_left_jaune.png').convert_alpha()

        self.body_vertical_jaune = pygame.image.load('body_vertical_jaune.png').convert_alpha()
        self.body_horizontal_jaune = pygame.image.load('body_horizontal_jaune.png').convert_alpha()

        self.body_tr_jaune = pygame.image.load('body_tr_jaune.png').convert_alpha()
        self.body_tl_jaune = pygame.image.load('body_tl_jaune.png').convert_alpha()
        self.body_br_jaune = pygame.image.load('body_br_jaune.png').convert_alpha()
        self.body_bl_jaune = pygame.image.load('body_bl_jaune.png').convert_alpha()


        self.head_up_orange = pygame.image.load('head_up_orange.png').convert_alpha() #SNAKE Orange
        self.head_down_orange = pygame.image.load('head_down_orange.png').convert_alpha()
        self.head_right_orange = pygame.image.load('head_right_orange.png').convert_alpha()
        self.head_left_orange = pygame.image.load('head_left_orange.png').convert_alpha()

        self.tail_up_orange = pygame.image.load('tail_up_orange.png').convert_alpha()
        self.tail_down_orange = pygame.image.load('tail_down_orange.png').convert_alpha()
        self.tail_right_orange = pygame.image.load('tail_right_orange.png').convert_alpha()
        self.tail_left_orange = pygame.image.load('tail_left_orange.png').convert_alpha()

        self.body_vertical_orange = pygame.image.load('body_vertical_orange.png').convert_alpha()
        self.body_horizontal_orange = pygame.image.load('body_horizontal_orange.png').convert_alpha()

        self.body_tr_orange = pygame.image.load('body_tr_orange.png').convert_alpha()
        self.body_tl_orange = pygame.image.load('body_tl_orange.png').convert_alpha()
        self.body_br_orange = pygame.image.load('body_br_orange.png').convert_alpha()
        self.body_bl_orange = pygame.image.load('body_bl_orange.png').convert_alpha()

        self.head_up_red = pygame.image.load('head_up_red.png').convert_alpha() #SNAKE ROUGE
        self.head_down_red = pygame.image.load('head_down_red.png').convert_alpha()
        self.head_right_red = pygame.image.load('head_right_red.png').convert_alpha()
        self.head_left_red = pygame.image.load('head_left_red.png').convert_alpha()

        self.tail_up_red = pygame.image.load('tail_up_red.png').convert_alpha()
        self.tail_down_red = pygame.image.load('tail_down_red.png').convert_alpha()
        self.tail_right_red = pygame.image.load('tail_right_red.png').convert_alpha()
        self.tail_left_red = pygame.image.load('tail_left_red.png').convert_alpha()

        self.body_vertical_red = pygame.image.load('body_vertical_red.png').convert_alpha()
        self.body_horizontal_red = pygame.image.load('body_horizontal_red.png').convert_alpha()

        self.body_tr_red = pygame.image.load('body_tr_red.png').convert_alpha()
        self.body_tl_red = pygame.image.load('body_tl_red.png').convert_alpha()
        self.body_br_red = pygame.image.load('body_br_red.png').convert_alpha()
        self.body_bl_red = pygame.image.load('body_bl_red.png').convert_alpha()


        self.head_up_purple = pygame.image.load('head_up_purple.png').convert_alpha() #SNAKE VIOLET
        self.head_down_purple = pygame.image.load('head_down_purple.png').convert_alpha()
        self.head_right_purple = pygame.image.load('head_right_purple.png').convert_alpha()
        self.head_left_purple = pygame.image.load('head_left_purple.png').convert_alpha()

        self.tail_up_purple = pygame.image.load('tail_up_purple.png').convert_alpha()
        self.tail_down_purple = pygame.image.load('tail_down_purple.png').convert_alpha()
        self.tail_right_purple = pygame.image.load('tail_right_purple.png').convert_alpha()
        self.tail_left_purple = pygame.image.load('tail_left_purple.png').convert_alpha()

        self.body_vertical_purple = pygame.image.load('body_vertical_purple.png').convert_alpha()
        self.body_horizontal_purple = pygame.image.load('body_horizontal_purple.png').convert_alpha()

        self.body_tr_purple = pygame.image.load('body_tr_purple.png').convert_alpha()
        self.body_tl_purple = pygame.image.load('body_tl_purple.png').convert_alpha()
        self.body_br_purple = pygame.image.load('body_br_purple.png').convert_alpha()
        self.body_bl_purple = pygame.image.load('body_bl_purple.png').convert_alpha()


        self.head_up_pink = pygame.image.load('head_up_pink.png').convert_alpha() #SNAKE ROSE
        self.head_down_pink = pygame.image.load('head_down_pink.png').convert_alpha()
        self.head_right_pink = pygame.image.load('head_right_pink.png').convert_alpha()
        self.head_left_pink = pygame.image.load('head_left_pink.png').convert_alpha()

        self.tail_up_pink = pygame.image.load('tail_up_pink.png').convert_alpha()
        self.tail_down_pink = pygame.image.load('tail_down_pink.png').convert_alpha()
        self.tail_right_pink = pygame.image.load('tail_right_pink.png').convert_alpha()
        self.tail_left_pink = pygame.image.load('tail_left_pink.png').convert_alpha()

        self.body_vertical_pink = pygame.image.load('body_vertical_pink.png').convert_alpha()
        self.body_horizontal_pink = pygame.image.load('body_horizontal_pink.png').convert_alpha()

        self.body_tr_pink = pygame.image.load('body_tr_pink.png').convert_alpha()
        self.body_tl_pink = pygame.image.load('body_tl_pink.png').convert_alpha()
        self.body_br_pink = pygame.image.load('body_br_pink.png').convert_alpha()
        self.body_bl_pink = pygame.image.load('body_bl_pink.png').convert_alpha()


    def load_sprites(self):
        """ Charge les sprites du serpent en fonction de sa couleur actuelle. """

        self.head_up = pygame.image.load(f'head_up_{self.color}.png').convert_alpha()
        self.head_down = pygame.image.load(f'head_down_{self.color}.png').convert_alpha()
        self.head_right = pygame.image.load(f'head_right_{self.color}.png').convert_alpha()
        self.head_left = pygame.image.load(f'head_left_{self.color}.png').convert_alpha()

        self.tail_up = pygame.image.load(f'tail_up_{self.color}.png').convert_alpha()
        self.tail_down = pygame.image.load(f'tail_down_{self.color}.png').convert_alpha()
        self.tail_right = pygame.image.load(f'tail_right_{self.color}.png').convert_alpha()
        self.tail_left = pygame.image.load(f'tail_left_{self.color}.png').convert_alpha()

        self.body_vertical = pygame.image.load(f'body_vertical_{self.color}.png').convert_alpha()
        self.body_horizontal = pygame.image.load(f'body_horizontal_{self.color}.png').convert_alpha()

        self.body_tr = pygame.image.load(f'body_tr_{self.color}.png').convert_alpha()
        self.body_tl = pygame.image.load(f'body_tl_{self.color}.png').convert_alpha()
        self.body_br = pygame.image.load(f'body_br_{self.color}.png').convert_alpha()
        self.body_bl = pygame.image.load(f'body_bl_{self.color}.png').convert_alpha()



    def set_color(self, new_color):
        """ Change la couleur du serpent et recharge les sprites. """
        self.color = new_color
        self.load_sprites()  # Recharge les images en fonction de la nouvelle couleur


    def draw_snake(self):  #enumerate : nous donne l'index sur l'objet dans lequel nous sommes dans notre liste
        self.update_head_graphics()  #MAJ automatique des graphiques de la tête
        self.update_tail_graphics()


        for index, block in enumerate(self.body): #pour regarder le bloc lui-même, ceux bloquées avant et le bloc qui vient après
            #1.We still need a rect for the positioning
            x_pos = int(block.x * cell_size)
            y_pos = int(block.y * cell_size)
            block_rect = pygame.Rect(x_pos, y_pos, cell_size, cell_size)

            #2.what direction is the face heading
            if index == 0: #Si ce rectangle est à la première place de la liste self.body alors nous allons placer le tête orientée vers la droite
                screen.blit(self.head, block_rect)
            elif index == len(self.body) - 1:  # obtenir dernier élément de la liste
                screen.blit(self.tail, block_rect)
            else:
                previous_block = self.body[index + 1] - block
                next_block = self.body[index - 1] - block
                if previous_block.x == next_block.x:
                    screen.blit(self.body_vertical, block_rect)
                elif previous_block.y == next_block.y:
                    screen.blit(self.body_horizontal, block_rect)
                else:
                    if previous_block.x == -1 and next_block.y == -1 or previous_block.y == -1 and next_block.x == -1:
                        screen.blit(self.body_tl, block_rect)
                    elif previous_block.x == -1 and next_block.y == 1 or previous_block.y == 1 and next_block.x == -1:
                        screen.blit(self.body_bl, block_rect)
                    elif previous_block.x == 1 and next_block.y == -1 or previous_block.y == -1 and next_block.x == 1:
                        screen.blit(self.body_tr, block_rect)
                    elif previous_block.x == 1 and next_block.y == 1 or previous_block.y == 1 and next_block.x == 1:
                        screen.blit(self.body_br, block_rect)

    def update_head_graphics(self):
        head_relation = self.body[1] - self.body[0]
        if head_relation == Vector2(1,0): self.head = self.head_left
        elif head_relation == Vector2(-1,0): self.head = self.head_right
        elif head_relation == Vector2(0,1): self.head = self.head_up
        elif head_relation == Vector2(0,-1): self.head = self.head_down

    def update_tail_graphics(self):
        tail_relation = self.body[-2] - self.body[-1]
        if tail_relation == Vector2(1,0): self.tail = self.tail_left
        elif tail_relation == Vector2(-1,0): self.tail = self.tail_right
        elif tail_relation == Vector2(0,1): self.tail = self.tail_up
        elif tail_relation == Vector2(0,-1): self.tail = self.tail_down

    def move_snake(self):
        if self.new_block == True:
            body_copy = self.body[:]
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy[:]
            self.new_block = False  #sinon va s'aggrandir à l'infini
        else:
            body_copy = self.body[:-1]
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy[:]

    def add_block(self):
        self.new_block = True

    def play_crunch_sound(self):
        self.crunch_sound.play()

    def reset(self):
        self.body = [Vector2(5,10), Vector2(4,10), Vector2(3,10)]
        self.direction = Vector2(0, 0)

class FRUIT:

    def __init__(self):
        # création position de x et y
        self.randomize()

    def draw_fruit(self):
        fruit_rect = pygame.Rect(int(self.pos.x * cell_size),int( self.pos.y * cell_size), cell_size, cell_size)
        screen.blit(self.image, fruit_rect) #Affiche la pomme

    def randomize(self):
        self.x = random.randint(0, cell_number - 1)
        self.y = random.randint(0, cell_number - 1)
        self.pos = Vector2(self.x, self.y)

        self.color = random.choice(["blue", "green", "jaune", "orange", "red", "purple", "pink"]) #liste couleur du serpent et permet de changer couleur de la pomme
        self.image = pygame.image.load(f'apple_{self.color}.png').convert_alpha()

class MAIN:
    def __init__(self):
        self.snake = SNAKE()  #snake : objet réel que noous avons créer
        self.fruit = FRUIT()

    def update(self):
        self.snake.move_snake()
        self.check_collision()
        self.check_fail()

    def draw_elements(self):
        self.draw_grass()
        self.fruit.draw_fruit()
        self.snake.draw_snake()
        self.draw_score()

    def check_collision(self): #pas vraiment une collision juste qu'ils se trouvent au même endroit
        if self.fruit.pos == self.snake.body[0]: #fruitposition and headsnake
            self.snake.add_block() #add another block to the snake
            self.snake.play_crunch_sound()
            self.snake.set_color(self.fruit.color) #Change la couleur de serpent en fonction de la pomme mangée
            self.fruit.randomize() #reposition de fruit + nouvelle couleur de pomme

        for block in self.snake.body[1:]:
            if block == self.fruit.pos :
                self.fruit.randomize()

    def check_fail(self):
        if not 0 <= self.snake.body[0].x < cell_number or not 0 <= self.snake.body[0].y < cell_number:#check if snake  isoutside of the screen
            self.game_over()

        for block in self.snake.body[1:]:#check if snake is hits itself
            if block == self.snake.body[0]:
                self.game_over()

    def game_over(self):
        self.snake.reset()


    def draw_grass(self):
      grass_color = Vert
      for row in range(cell_number):
        if row % 2 == 0:
            for col in range(cell_number):
                if col % 2 == 0:
                    grass_rect= pygame.Rect(col * cell_size,row * cell_size,cell_size,cell_size)
                    pygame.draw.rect(screen,grass_color,grass_rect)
        else:
            for col in range(cell_number):
                    if col % 2 != 0:
                        grass_rect= pygame.Rect(col * cell_size,row * cell_size,cell_size,cell_size)
                        pygame.draw.rect(screen,grass_color,grass_rect)

    def draw_score(self):
        score_text = str(len(self.snake.body) - 3)
        score_surface = game_font.render(score_text,True,(Noir))
        score_x = int(cell_size * cell_number - 60)
        score_y = int(cell_size * cell_number - 40)
        score_rect = score_surface.get_rect(center = (score_x, score_y))
        apple_rect = apple.get_rect(midright = (score_rect.left,score_rect.centery))
        bg_rect = pygame.Rect(apple_rect.left, apple_rect.top, apple_rect.width + score_rect.width + 6, apple_rect.height)

        pygame.draw.rect(screen,(Vert),bg_rect)
        screen.blit(score_surface, score_rect)
        screen.blit(apple,apple_rect)
        pygame.draw.rect(screen,(Noir),bg_rect, 2) #Cadre noir autour du score

#initialise pygame
pygame.mixer.pre_init(44100,-16,2,512) #pour jouer le son immédiatement
pygame.init()
cell_size = 40
cell_number = 15
screen = pygame.display.set_mode((cell_number * cell_size, cell_number * cell_size))
clock = pygame.time.Clock()
apple = pygame.image.load('apple.png').convert_alpha()
game_font = pygame.font.Font('PoetsenOne-Regular.ttf', 25)
Vert = (173,114,76)
Noir = (0,0,0)
Bleu = (0,0,200)

SCREEN_UPDATE = pygame.USEREVENT
pygame.time.set_timer(SCREEN_UPDATE, 150)

main_game = MAIN()

while True: #Surface d'affichage
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()    #termine tout type de code sur lequel il est éxécuté, ici on s'assure que notre code est définitivement fermé
        if event.type == SCREEN_UPDATE:
            main_game.update()
        if event.type == pygame.KEYDOWN:     #lorsque nous appuyons sur up key nous voulons monter cependant si nous nous déplaçons vers le bas cela ne va pas fonctionner car on perdera immédiatiatement
            if event.key == pygame.K_UP:
                if main_game.snake.direction.y != 1:  #Nous voulons donc vérifier si la direction de y est égale à tout sauf 1 car déplacement vers la bas
                    main_game.snake.direction = Vector2(0, -1)
            if event.key == pygame.K_RIGHT:
                if main_game.snake.direction.x != -1:
                    main_game.snake.direction = Vector2(1, 0)
            if event.key == pygame.K_DOWN:
                if main_game.snake.direction.y != -1:
                    main_game.snake.direction = Vector2(0, 1)
            if event.key == pygame.K_LEFT:
                if main_game.snake.direction.x != 1:
                    main_game.snake.direction = Vector2(-1, 0)


    screen.fill((138,88,56))
    main_game.draw_elements()
    pygame.display.update()
    clock.tick(60) #images par second

# === TESTS ===

# Test de la création du serpent
def test_snake_creation():
    snake = Snake()
    assert len(snake.body) == 1

# Test du déplacement du serpent
def test_snake_movement():
    snake = Snake()
    initial_position = snake.body[0]
    snake.move()
    assert snake.body[0] == (initial_position[0] + CELL_SIZE, initial_position[1])

# Test de la croissance du serpent
def test_snake_growth():
    snake = Snake()
    snake.grow()
    assert len(snake.body) == 2

# Test de collision du serpent avec lui-même
def test_snake_self_collision():
    snake = Snake()
    snake.body = [(100, 100), (120, 100), (140, 100), (100, 100)]  # Collision simulée
    assert snake.check_collision() is True

# Test de la position du fruit
def test_fruit_position():
    fruit = Fruit()
    x, y = fruit.position
    assert 0 <= x < WIDTH and 0 <= y < HEIGHT

if __name__ == "__main__":  #Exécute ce qui suit, seulement si ce fichier est lancé directement et qu'il n'est pas importé dans un autre fichier
    pytest.main()


pygame.quit()

