import pygame

class TopBar:
    def __init__(self, width, height, button_specs):
        self.height = height
        self.buttons = []
        x_offset = 10
        for spec in button_specs:
            rect = pygame.Rect(x_offset, 5, 100, self.height - 10)
            self.buttons.append({'rect': rect, 'label': spec['label'], 'action': spec['action']})
            x_offset += 110

    def draw(self, screen):
        pygame.draw.rect(screen, (200, 200, 200), (0, 0, screen.get_width(), self.height))
        font = pygame.font.SysFont("Arial", 20)
        for btn in self.buttons:
            pygame.draw.rect(screen, (150, 150, 150), btn['rect'])
            text = font.render(btn['label'], True, (0, 0, 0))
            screen.blit(text, (btn['rect'].x + 10, btn['rect'].y + 5))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            for btn in self.buttons:
                if btn['rect'].collidepoint(event.pos):
                    btn['action']()

# Example usage in your main loop:
def button1_action():
    print("Button 1 pressed!")

def button2_action():
    print("Button 2 pressed!")

top_bar = TopBar(1800, 40, [
    {'label': 'Button1', 'action': button1_action},
    {'label': 'Button2', 'action': button2_action}
])

# In your main loop:
# top_bar.draw(screen)
# top_bar.handle_event(event)