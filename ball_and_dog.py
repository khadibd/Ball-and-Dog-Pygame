
# -*- coding: utf-8 -*-
"""
Created on thursday Jan 1 11:04:17 2024

@author: Bouadi Khadija
"""

import pygame
import math

pygame.init()


class Ball:
    def __init__(self, x, y, ponte):
        self.Px = x
        self.Py = y
        self.sensx = True
        self.sensy = True
        self.p = ponte
        self.display = False
        self.speed = 0.05


class Dog:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.color = (255, 255, 0)  # Yellow color
        self.speed = 0.05  # Adjust this value as needed
        self.x = 250  # Initial x position (center of the window)
        self.y = 250  # Initial y position (center of the window)

    def update_position(self, ball):
        # Calculate the vector from the dog to the ball
        dx = ball.Px - self.x
        dy = ball.Py - self.y

        # Calculate the distance between the dog and the ball
        distance = math.sqrt(dx ** 2 + dy ** 2)

        # Normalize the vector
        if distance != 0:
            dx /= distance
            dy /= distance

        # Update the position of the dog based on the normalized vector
        self.x += dx * self.speed
        self.y += dy * self.speed

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, (int(self.x), int(self.y), self.width, self.height))


# Set up the drawing window
screen = pygame.display.set_mode([500, 500])
running = True
ball = Ball(250, 250, 1)
dog = Dog(50, 50)

def f(x):
    return x * x

sensor_1_zone = lambda x, y: f(x) + f(y)
sensor_2_zone = lambda x, y: f(x - 500) + f(y)
sensor_3_zone = lambda x, y: f(x - 500) + f(y - 500)
sensor_4_zone = lambda x, y: f(x) + f(y - 500)

radius = 300


def which_zone(x, y):
    List = list()
    if sensor_1_zone(x, y) < f(radius):
        List.append(1)
    else:
        List.append(0)
    if sensor_2_zone(x, y) < f(radius):
        List.append(1)
    else:
        List.append(0)
    if sensor_3_zone(x, y) < f(radius):
        List.append(1)
    else:
        List.append(0)
    if sensor_4_zone(x, y) < f(radius):
        List.append(1)
    else:
        List.append(0)
    return List


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            posStart = pygame.mouse.get_pos()
            (ball.Px, ball.Py) = posStart
            ball.display = False
        if event.type == pygame.MOUSEBUTTONUP:
            posEnd = pygame.mouse.get_pos()
            ball.display = True
            if (posEnd[0] - posStart[0]) > 0:
                ball.sensx = True
            else:
                ball.sensx = False
            if (posEnd[0] - posStart[0]) != 0:
                ball.p = (posEnd[1] - posStart[1]) / (posEnd[0] - posStart[0])
            if (posEnd[1] - posStart[1]) > 0:
                ball.sensy = True
            else:
                ball.sensy = False

    screen.fill((255, 255, 255))

    if ball.display:
        PBall = pygame.draw.circle(screen, (0, 255, 0), (ball.Px, ball.Py), 10)

        if abs(ball.p) > 1:
            if ball.sensy:
                ball.Px += ball.speed * (1 / ball.p)
                ball.Py += ball.speed
            else:
                ball.Px -= ball.speed * (1 / ball.p)
                ball.Py -= ball.speed
        else:
            if ball.sensx:
                ball.Px += ball.speed
                ball.Py += ball.speed * ball.p
            else:
                ball.Px -= ball.speed
                ball.Py -= ball.speed * ball.p

        if ball.Px + 10 > 500 or ball.Px - 10 < 0:
            ball.sensx = not ball.sensx
            ball.p = -ball.p
        if ball.Py + 10 > 500 or ball.Py - 10 < 0:
            ball.p = -ball.p
            ball.sensy = not ball.sensy

        # Update the position of the dog based on the ball's position
        dog.update_position(ball)

        # Draw the ball
        PBall = pygame.draw.circle(screen, (0, 255, 0), (ball.Px, ball.Py), 10)

        # Draw the dog
        dog.draw(screen)

        # Determine the ball's position relative to zones
        zones = which_zone(ball.Px, ball.Py)

        if zones.count(1) == 1:
            number = zones.index(1) + 1
            PBall = pygame.draw.circle(screen, (255, 0, 0), (ball.Px, ball.Py), 10)
            print("The ball is in the zone of sensor number: " + str(number))

        elif zones.count(1) == 2:
            list_of_indexes = [i + 1 for i in range(4) if zones[i] == 1]
            PBall = pygame.draw.circle(screen, (0, 0, 255), (ball.Px, ball.Py), 10)
            print("The ball is in the intersection of zones: " + str(list_of_indexes[0]) + " and " + str(list_of_indexes[1]))

        elif zones.count(1) == 3:
            list_of_indexes = [i + 1 for i in range(4) if zones[i] == 1]
            PBall = pygame.draw.circle(screen, (0, 255, 0), (ball.Px, ball.Py), 10)
            print("The ball is in the intersection of zones: " + str(list_of_indexes[0]) + " and " + str(
                list_of_indexes[1]) + " and " + str(list_of_indexes[2]))

        else:
            print("The ball is in the intersection of the 4 zones.")
            PBall = pygame.draw.circle(screen, (0, 0, 0), (ball.Px, ball.Py), 10)

    pygame.display.flip()

pygame.quit()