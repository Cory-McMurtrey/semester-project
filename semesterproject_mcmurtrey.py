import pygame
import random

#GAME SETTINGS
WIDTH = 800
HEIGHT = 600
FPS = 60

WINNING_SCORE = 3

BALL_SPEED = 5
PLAYER_SPEED = 5
AI_SPEED = 10

BACKGROUND_COLOR = (0, 0, 0) #Black
WHITE = (255, 255, 255)
YELLOW = (255, 255, 100)
BLUE = (100, 200, 255)
GREEN = (100, 255, 100)
RED = (255, 100, 100)
GREY = (180, 180, 180)

PLAYER_COLOR = (25, 117, 192)
AI_COLOR = (226, 34, 59)


#This class inherits from pygame's Sprite
class GameSprite(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, color):
        super().__init__()
        
        self.image = pygame.Surface((width, height))
        self.image.fill(color)
        
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = BALL_SPEED

#The Parent Paddle Class
class BasePaddle(GameSprite):
    
    def keep_in_bounds(self, screen_height):
        
        if self.rect.top < 0:
            self.rect.top = 0
        
        if self.rect.bottom > screen_height:
            self.rect.bottom = screen_height

#The Child Classes with Unique Movement
class HumanPaddle(BasePaddle):
    
    def __init__(self, x, y, width, height, color, up_key, down_key):
        
        super().__init__(x, y, width, height, color)
        
        self.up_key = up_key
        self.down_key = down_key
        self.speed = PLAYER_SPEED

    def update(self, screen_height):
        
        keys = pygame.key.get_pressed()
        
        if keys[self.up_key]:
            self.rect.y -= self.speed
        
        if keys[self.down_key]:
            self.rect.y += self.speed

        #Prevent the Player paddle from movig off the screen
        self.keep_in_bounds(screen_height)

class AIPaddle(BasePaddle):
    
    def __init__(self, x, y, width, height, color):
        
        super().__init__(x, y, width, height, color)
        
        self.speed = AI_SPEED #This slows the AI player down a bit allowing for the player a chance beat it

    def update(self, ball, screen_height):
        
        difference = ball.rect.centery - self.rect.centery
        
        #Give the AI a small reaction threshold
        if abs(difference) > 10:

            if difference > 0:
                self.rect.y += self.speed
            else:
                self.rect.y -= self.speed

        #Prevent the AI paddle from moving off the screen
        self.keep_in_bounds(screen_height)

#Creating the ball object class
class Ball(GameSprite):
    
    def __init__(self, x, y, size, color):
        
        super().__init__(x, y, size, size, color)
        
        #Make the square surface transparent
        self.image = pygame.Surface((size, size), pygame.SRCALPHA)

        #Draw an ellipse as the ball
        pygame.draw.ellipse(self.image, color, (0, 0, size, size))
        
        self.reset(x, y)

    def reset(self, x, y):
        
        self.rect.center = (x, y)
        
        #choose a random starting position for the ball
        self.dx = self.speed * random.choice([-1, 1])
        self.dy = self.speed * random.choice([-1, 1])

    def update(self, screen_width, screen_height, paddles):
        
        #Move the ball
        self.rect.x += self.dx
        self.rect.y += self.dy

        #Clamps the top/bottom walls so that the ball doesn't get stuck
        if self.rect.top <= 0:
            self.rect.top = 0
            self.dy *= -1
        elif self.rect.bottom >= screen_height:
            self.rect.bottom = screen_height
            self.dy *= -1

        #Bounce the ball off the paddles
        hit_paddles = pygame.sprite.spritecollide(self, paddles, False)
        
        if hit_paddles:
            
            paddle = hit_paddles[0]

            #Repostion the ball outside of the paddle
            if self.dx < 0: #Ball was moving to the left
                self.rect.left = paddle.rect.right
            elif self.dx > 0: #Ball was moving to the right
                self.rect.right = paddle.rect.left

            #Reverse the horizontal direction
            self.dx *= -1

            #Calculates the bounce angle
            offset = (self.rect.centery - paddle.rect.centery) / (paddle.rect.height / 2)
            
            self.dy = max(-5, min(5, int(offset * self.speed)))

            #Prevents perfect horizontal movement
            if self.dy == 0:
                self.dy = random.choice([-2,2])

        #Check for scoring
        if self.rect.left <= 0:
            self.reset(screen_width // 2, screen_height // 2)
            return "Player2"
        
        if self.rect.right >= screen_width:
            self.reset(screen_width // 2, screen_height // 2)
            return "Player1"
        
        return None

class Scoreboard:

    def __init__(self):
        
        self.player1_score = 0
        self.player2_score = 0

        self.font = pygame.font.Font(None, 64)

    def reset(self):

        self.player1_score = 0
        self.player2_score = 0

    def add_point(self, player):
        if player == "Player1":
            self.player1_score += 1
        elif player == "Player2":
            self.player2_score += 1

    def check_winner(self, winning_score):

        if self.player1_score >= winning_score:
            return "Player1"
        elif self.player2_score >= winning_score:
            return "Player2"

        return None

    def draw(self, screen, screen_width):

        #Draw the scoreboard at the top center
        score_text = self.font.render(f"{self.player1_score} {self.player2_score}", True, WHITE)
        
        screen.blit(score_text, score_text.get_rect(center=(screen_width // 2, 50)))

class PongGame:
    
    def __init__(self):
        
        pygame.init()

        #Setting up the window
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))

        pygame.display.set_caption("Pong")
        
        self.clock = pygame.time.Clock()
        self.running = True

        #Creating game states
        self.game_state = "MENU"
        self.is_two_player = False

        #Fonts
        self.title_font = pygame.font.Font(None, 80)
        self.font = pygame.font.Font(None, 64)
        self.small_font = pygame.font.Font(None, 36)

        #The Scoreboard
        self.scoreboard = Scoreboard()

        #Creating the game objects
        self.player1_paddle = HumanPaddle(50, HEIGHT // 2, 15, 100, PLAYER_COLOR, pygame.K_w, pygame.K_s)
        self.player2_paddle = AIPaddle(WIDTH - 50, HEIGHT // 2, 15, 100, AI_COLOR)

        self.ball = Ball(WIDTH // 2, HEIGHT // 2, 15, WHITE)

        #Create sprite groups
        self.paddle_sprites = pygame.sprite.Group(self.player1_paddle, self.player2_paddle)
        self.game_sprites = pygame.sprite.Group(self.player1_paddle, self.player2_paddle, self.ball)

    #Start/Restart Match
    def start_match(self, is_two_player):
        
        self.is_two_player = is_two_player

        self.scoreboard.reset()

        #Reset player 1
        self.player1_paddle.rect.centery = HEIGHT // 2
    
        #Create the player 2 paddle
        if self.is_two_player:
            self.player2_paddle = HumanPaddle(WIDTH - 50, HEIGHT // 2, 15, 100, AI_COLOR, pygame.K_UP, pygame.K_DOWN)
        else:
            self.player2_paddle = AIPaddle(WIDTH - 50, HEIGHT // 2, 15, 100, AI_COLOR)

        #Center the newly created paddle object
        self.player2_paddle.rect.centery = HEIGHT // 2
    
        #Rebuild the sprite groups
        self.paddle_sprites = pygame.sprite.Group(self.player1_paddle, self.player2_paddle)
        self.game_sprites = pygame.sprite.Group(self.player1_paddle, self.player2_paddle, self.ball)
        
        #Reset the ball
        self.ball.reset(WIDTH // 2, HEIGHT // 2)
        
        self.game_state = "PLAYING"

    #Handling Events
    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:
                #Main menu
                if self.game_state == "MENU":

                    if event.key == pygame.K_1:
                        self.start_match(False)
                    elif event.key == pygame.K_2:
                        self.start_match(True)
                
                #Game Over Screen
                elif self.game_state == "GAME_OVER":

                    if event.key == pygame.K_SPACE:
                        self.start_match(self.is_two_player)
                    elif event.key == pygame.K_m:
                        self.game_state = "MENU"

    #Update the game objects
    def update(self):

        if self.game_state != "PLAYING":
            return

        #Update Player 1
        self.player1_paddle.update(HEIGHT)

        #Update Player 2
        if isinstance(self.player2_paddle, AIPaddle):
            self.player2_paddle.update(self.ball, HEIGHT)
        else:
            self.player2_paddle.update(HEIGHT)

        #Update ball
        scorer = self.ball.update(WIDTH, HEIGHT, self.paddle_sprites)

        #Update the Scoreboard
        if scorer:
            self.scoreboard.add_point(scorer)

        #Check for a winner
        winner = self.scoreboard.check_winner(WINNING_SCORE)

        if winner:
            self.game_state = "GAME_OVER"

    #Drawing the Main Menu
    def draw_menu(self):

        title_text = self.title_font.render("PONG", True, WHITE)
        self.screen.blit(title_text, title_text.get_rect(center=(WIDTH // 2, 150)))

        p1_text = self.small_font.render("Press 1 for 1-Player (W/S vs AI)", True, YELLOW)
        self.screen.blit(p1_text, p1_text.get_rect(center=(WIDTH // 2, 280)))
        
        p2_text = self.small_font.render("Press 2 for 2-Players (W/S vs UP/DOWN)", True, BLUE)
        self.screen.blit(p2_text, p2_text.get_rect(center=(WIDTH // 2, 340)))

    #Draw Game Screen
    def draw_game(self):
        #Draw dashed center lines
        for y in range(15, HEIGHT - 15, 30):
            
            if y < 85:
                continue
            
            if self.game_state == "GAME_OVER" and 220 < y < 390:
                continue
                         
            pygame.draw.rect(self.screen, WHITE, (WIDTH // 2 - 2, y, 4, 15))
         
        #Draw the sprites
        self.game_sprites.draw(self.screen)

        #Draw the scoreboard
        self.scoreboard.draw(self.screen, WIDTH)

    #Draw the game over screen
    def draw_game_over(self):

        if self.is_two_player:

            if self.scoreboard.player1_score >= WINNING_SCORE:
                
                winner_msg = "PLAYER 1 WINS!"
                winner_color = PLAYER_COLOR
            
            else:

                 winner_msg = "PLAYER 2 WINS!" 
                 winner_color = AI_COLOR

        else:

            if self.scoreboard.player1_score>= WINNING_SCORE:
                
                winner_msg = "YOU WIN!"
                winner_color = GREEN

            else:

                winner_msg = "GAME OVER!"
                winner_color = RED
                    
        win_text = self.font.render(winner_msg, True, winner_color)
        self.screen.blit(win_text, win_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40)))
        
        restart_text = self.small_font.render("Press SPACE to Rematch", True, WHITE)
        self.screen.blit(restart_text, restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20)))
        
        menu_text = self.small_font.render("Press M for Main Menu", True, GREY)
        self.screen.blit(menu_text, menu_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 65)))

    #Draw everything
    def draw(self):

        self.screen.fill(BACKGROUND_COLOR)

        if self.game_state == "MENU":
            self.draw_menu()
        else:
            self.draw_game()

        if self.game_state == "GAME_OVER":
            self.draw_game_over()

        pygame.display.flip()

    #Main Game Loop
    def run(self):

        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()
         

def main():
    game = PongGame()
    game.run()

if __name__ == '__main__':
    main()