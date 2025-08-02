#!/usr/bin/env python3

import pygame
import sys
import math

pygame.init()

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (200, 200, 200)
DARK_GRAY = (100, 100, 100)
LIGHT_GRAY = (240, 240, 240)
ORANGE = (255, 159, 10)
DARK_ORANGE = (200, 120, 0)
BLUE = (0, 122, 255)
DARK_BLUE = (0, 90, 200)

# Window settings
WIDTH = 320
HEIGHT = 500
BUTTON_HEIGHT = 60
DISPLAY_HEIGHT = 100

class Button:
    def __init__(self, x, y, width, height, text, bg_color, text_color, action):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.bg_color = bg_color
        self.text_color = text_color
        self.action = action
        self.is_pressed = False
        
    def draw(self, screen, font):
        color = self.bg_color
        if self.is_pressed:
            color = tuple(int(c * 0.8) for c in self.bg_color)
            
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, BLACK, self.rect, 2)
        
        text_surface = font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
        
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.is_pressed = True
                return True
        elif event.type == pygame.MOUSEBUTTONUP:
            self.is_pressed = False
        return False

class Calculator:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Calculator")
        
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 24)
        
        self.current = "0"
        self.previous = ""
        self.operation = ""
        self.need_clear = False
        
        self.create_buttons()
        
    def create_buttons(self):
        self.buttons = []
        
        # Button layout
        button_width = WIDTH // 4
        button_layouts = [
            [("C", self.clear), ("±", self.toggle_sign), ("%", self.percentage), ("÷", lambda: self.set_operation("/"))],
            [("7", lambda: self.append_number("7")), ("8", lambda: self.append_number("8")), ("9", lambda: self.append_number("9")), ("×", lambda: self.set_operation("*"))],
            [("4", lambda: self.append_number("4")), ("5", lambda: self.append_number("5")), ("6", lambda: self.append_number("6")), ("−", lambda: self.set_operation("-"))],
            [("1", lambda: self.append_number("1")), ("2", lambda: self.append_number("2")), ("3", lambda: self.append_number("3")), ("+", lambda: self.set_operation("+"))],
            [("0", lambda: self.append_number("0")), (".", self.append_decimal), ("=", self.calculate)]
        ]
        
        y_offset = DISPLAY_HEIGHT
        
        for row_idx, row in enumerate(button_layouts):
            x_offset = 0
            for col_idx, (text, action) in enumerate(row):
                # Determine button color
                if text in ["÷", "×", "−", "+", "="]:
                    bg_color = ORANGE
                    text_color = WHITE
                elif text in ["C", "±", "%"]:
                    bg_color = LIGHT_GRAY
                    text_color = BLACK
                else:
                    bg_color = WHITE
                    text_color = BLACK
                
                # Special case for 0 button (double width)
                if text == "0":
                    button = Button(x_offset, y_offset, button_width * 2, BUTTON_HEIGHT, 
                                  text, bg_color, text_color, action)
                    x_offset += button_width * 2
                else:
                    button = Button(x_offset, y_offset, button_width, BUTTON_HEIGHT, 
                                  text, bg_color, text_color, action)
                    x_offset += button_width
                
                self.buttons.append(button)
            
            y_offset += BUTTON_HEIGHT
    
    def append_number(self, number):
        if self.need_clear or self.current == "0":
            self.current = number
            self.need_clear = False
        else:
            if len(self.current) < 9:  # Limit display length
                self.current += number
    
    def append_decimal(self):
        if self.need_clear:
            self.current = "0."
            self.need_clear = False
        elif "." not in self.current:
            self.current += "."
    
    def clear(self):
        self.current = "0"
        self.previous = ""
        self.operation = ""
        self.need_clear = False
    
    def toggle_sign(self):
        if self.current != "0":
            if self.current.startswith("-"):
                self.current = self.current[1:]
            else:
                self.current = "-" + self.current
    
    def percentage(self):
        try:
            value = float(self.current)
            self.current = str(value / 100)
            self.need_clear = True
        except:
            self.current = "Error"
            self.need_clear = True
    
    def set_operation(self, op):
        if self.previous and self.operation and not self.need_clear:
            self.calculate()
        self.previous = self.current
        self.operation = op
        self.need_clear = True
    
    def calculate(self):
        if self.previous and self.operation:
            try:
                prev = float(self.previous)
                curr = float(self.current)
                
                if self.operation == "+":
                    result = prev + curr
                elif self.operation == "-":
                    result = prev - curr
                elif self.operation == "*":
                    result = prev * curr
                elif self.operation == "/":
                    if curr != 0:
                        result = prev / curr
                    else:
                        self.current = "Error"
                        self.need_clear = True
                        return
                
                # Format result
                if result == int(result):
                    self.current = str(int(result))
                else:
                    self.current = f"{result:.6f}".rstrip('0').rstrip('.')
                
                self.previous = ""
                self.operation = ""
                self.need_clear = True
                
            except:
                self.current = "Error"
                self.need_clear = True
    
    def draw_display(self):
        # Display background
        pygame.draw.rect(self.screen, BLACK, (0, 0, WIDTH, DISPLAY_HEIGHT))
        
        # Show operation if any
        if self.operation:
            op_text = self.font_small.render(f"{self.previous} {self.operation}", True, GRAY)
            self.screen.blit(op_text, (10, 10))
        
        # Show current number
        display_text = self.current
        if len(display_text) > 9:
            display_text = display_text[:9]
        
        text_surface = self.font_large.render(display_text, True, WHITE)
        text_rect = text_surface.get_rect(right=WIDTH - 10, centery=DISPLAY_HEIGHT // 2 + 10)
        self.screen.blit(text_surface, text_rect)
    
    def run(self):
        clock = pygame.time.Clock()
        running = True
        
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                for button in self.buttons:
                    if button.handle_event(event):
                        button.action()
            
            # Clear screen
            self.screen.fill(WHITE)
            
            # Draw display
            self.draw_display()
            
            # Draw buttons
            for button in self.buttons:
                button.draw(self.screen, self.font_medium)
            
            pygame.display.flip()
            clock.tick(60)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    calc = Calculator()
    calc.run()