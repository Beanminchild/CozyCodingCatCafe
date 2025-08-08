import iso
from Terrain import *
from Heightmap import *
from ui import TopBar




class Example():

    def __init__(self):
        pygame.init()
        pygame.display.set_caption("PySmallIsoExample")
        icon = pygame.image.load("assets/icon.png")
        pygame.display.set_icon(icon)




        screen = pygame.display.set_mode((1800, 1000), pygame.RESIZABLE | pygame.DOUBLEBUF | pygame.HWSURFACE)
        self.screen = screen

        # In your Example.__init__ method, after setting up self.screen:
        self.top_bar = TopBar(1800, 40, [
                    {'label': '+', 'action': self.zoom_in},
                    {'label': '-', 'action': self.zoom_out}
                ])

        input = iso.Input()

        scene = iso.Scene()

        viewport = iso.Viewport(screen, scene)
        self.viewport = viewport


        scroller = iso.Scroller(viewport, input)
        scroller.enable()

        updater = iso.Updater()
        self.updater = updater

        sprite_picker = iso.SpritePicker(input, viewport)
        sprite_picker.enable()

        sprite_grabber = iso.SpriteGrabber(input, viewport)
        sprite_grabber.enable()

        img = iso.load_image("assets/CatPackFree/Idle.png")
        img.set_colorkey((255, 0, 255))
        spr = ImageSprite(img)
        spr.layer = 1
        scene.add_sprite(spr)

        img = iso.load_image("assets/CatPackFree/Box3.png")
        img.set_colorkey((255, 0, 255))
        spr = ImageSprite(img)
        spr.layer = 1
        spr.set_location(Vector3D(0.5, 0, 0))
        scene.add_sprite(spr)

        img = iso.load_image("assets/CatPackFree/Furnitures.png")
        img.set_colorkey((255, 0, 255))
        spr = ImageSprite(img)
        spr.layer = 1
        spr.set_location(Vector3D(0.5, 0.5, 0))
        scene.add_sprite(spr)

        hm = SimplexHeightmap(10, 10)
        terrain = Terrain(hm)
        scene.add_sprite(terrain)


        done = False
        clock = pygame.time.Clock()
        while not done:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    done = True
                else:
                    input.handle_event(event)
                    self.top_bar.handle_event(event)

            self.redraw()
            self.update()
            pygame.display.flip()
            clock.tick(60)

    def redraw(self):
        self.screen.fill((255, 255, 255))
        self.viewport.draw()
        self.top_bar.draw(self.screen)

    def update(self):
        self.updater.update()

    def zoom_in(self):
        # Increase the viewport scale to zoom in
        current_scale = self.viewport.scale
        new_scale = current_scale * 1.2  # Increase by 20%
        self.viewport.scale = new_scale
        print(f"Zoomed in. New scale: {new_scale}")

    def zoom_out(self):
        # Decrease the viewport scale to zoom out
        current_scale = self.viewport.scale
        new_scale = max(0.1, current_scale * 0.8)  # Decrease by 20%, with a minimum scale
        self.viewport.scale = new_scale
        print(f"Zoomed out. New scale: {new_scale}")


if __name__ == "__main__":
    game = Example()
