from turtle import Turtle, Screen
from random import randint, random


"""
This class focuses on creating the actual track. Track will be consistent between games
Wet zones will be "randomized" to an extent, there will be three to four different layouts
of wet zones and the program will randomly choose one when it is first run
"""
class track():
    """
    Builds the main track
    """
    def buildTrack(self):
        self.leftLn = Turtle(visible=False)
        self.rightLn = Turtle(visible=False)
        self.leftLn.speed("fastest")
        self.rightLn.speed("fastest")
        self.leftLn.penup()
        self.rightLn.penup()
        self.leftLn.goto(-700,40)
        self.rightLn.goto(-700,-40)
        self.leftLn.pendown()
        self.rightLn.pendown()
        self.leftLn.width(5)
        self.rightLn.width(5)
        self.leftLn.forward(200)
        self.rightLn.forward(300)
        self.leftLn.left(90)
        self.rightLn.left(90)
        self.leftLn.forward(300)
        self.rightLn.forward(300)
        self.leftLn.right(90)
        self.rightLn.right(90)
        self.leftLn.forward(250)
        self.rightLn.forward(50)
        self.leftLn.right(90)
        self.rightLn.right(90)
        self.leftLn.forward(700)
        self.rightLn.forward(700)
        self.leftLn.left(90)
        self.rightLn.left(90)
        self.leftLn.forward(400)
        self.rightLn.forward(600)
        self.leftLn.left(90)
        self.rightLn.left(90)
        self.leftLn.forward(550)
        self.rightLn.forward(550)
        self.leftLn.right(90)
        self.rightLn.right(90)
        self.leftLn.forward(250)
        self.rightLn.forward(50)
        self.leftLn.right(90)
        self.rightLn.right(90)
        self.leftLn.forward(150)
        self.rightLn.forward(150)
        self.leftLn.left(90)
        self.rightLn.left(90)
        self.leftLn.forward(250)
        self.rightLn.forward(350)


    """
    Sets the start and finish lines
    """
    def startAndFinish(self):
        self.start = Turtle(visible=False)
        self.finish = Turtle(visible=False)
        self.start.speed("fastest")
        self.finish.speed("fastest")
        self.start.color("#FF2400")
        self.start.width(5)
        self.start.penup()
        self.start.goto(-700,55)
        self.start.write("Start", font=('Arial', 20))
        self.start.pendown()
        self.start.right(90)
        self.start.forward(115)
        self.finish.color("#FF2400")
        self.finish.width(5)
        self.finish.penup()
        self.finish.goto(600,55)
        self.finish.write("Finish", font=('Arial', 20))
        self.finish.goto(650,55)
        self.finish.pendown()
        self.finish.right(90)
        self.finish.forward(115)


    """
    Sets the slip zones
    """
    def wetZone(self):
        self.wet1 = Turtle()
        self.wet2 = Turtle(visible=False)
        self.wet3 = Turtle(visible=False)
        self.wet4 = Turtle(visible=False)
        self.wet1.speed("fastest")
        self.wet2.speed("fastest")
        self.wet3.speed("fastest")
        self.wet4.speed("fastest")
        self.wet1.color("#4f86f7")
        self.wet1.penup()
        self.wet1.goto(-500,220)
        self.wet1.pendown()
        self.wet1.begin_fill()
        self.wet1.width(5)
        self.wet1.forward(100)
        self.wet1.right(90)
        self.wet1.forward(80)
        self.wet1.right(90)
        self.wet1.forward(100)
        self.wet1.right(90)
        self.wet1.forward(80)
        self.wet1.end_fill()
        self.wet1.penup()
        self.wet1.goto(-450,185)
        self.wet2.color("#4f86f7")
        self.wet2.penup()
        self.wet2.goto(-50,-360)
        self.wet2.pendown()
        self.wet2.begin_fill()
        self.wet2.width(5)
        self.wet2.forward(100)
        self.wet2.right(90)
        self.wet2.forward(80)
        self.wet2.right(90)
        self.wet2.forward(100)
        self.wet2.right(90)
        self.wet2.forward(80)
        self.wet2.end_fill()
        self.wet2.penup()
        self.wet2.goto(0,-395)
        self.wet3.color("#4f86f7")
        self.wet3.penup()
        self.wet3.goto(150,190)
        self.wet3.pendown()
        self.wet3.begin_fill()
        self.wet3.width(5)
        self.wet3.forward(100)
        self.wet3.right(90)
        self.wet3.forward(80)
        self.wet3.right(90)
        self.wet3.forward(100)
        self.wet3.right(90)
        self.wet3.forward(80)
        self.wet3.end_fill()
        self.wet3.penup()
        self.wet3.goto(200,155)
        self.wet4.color("#4f86f7")
        self.wet4.penup()
        self.wet4.goto(450,40)
        self.wet4.pendown()
        self.wet4.begin_fill()
        self.wet4.width(5)
        self.wet4.forward(100)
        self.wet4.right(90)
        self.wet4.forward(80)
        self.wet4.right(90)
        self.wet4.forward(100)
        self.wet4.right(90)
        self.wet4.forward(80)
        self.wet4.end_fill()
        self.wet4.penup()
        self.wet4.goto(500,5)




"""
This class will handle decisions in regards to the actual race. Will move the turtles and read if
they pass powerups or they are in wetzones
"""
class granPrix(track):
    """
    creates the objects for the finish line, counters, and winner's message. Also uses the super
    function to initialize the player's and computer's turtles
    """
    def __init__(self):
        self.finishLine = 650
        self.pCounter = 0
        self.cCounter = 0
        self.pBoostCount = 3
        self.cBoostCount = 3
        self.pTraction = False
        self.pTracAct = 10
        self.pTracCount = 3
        self.cTraction = False
        self.cTracAct = 10
        self.cTracCount = 3
        self.pAnchCount = 3
        self.pAnchAct = 15
        self.pAnchor = False
        self.cAnchCount = 3
        self.cAnchAct = 15
        self.cAnchor = False
        self.pInfo = Turtle(visible=False)
        self.pInfo.penup()
        self.pInfo.goto(-500, -200)
        self.cInfo = Turtle(visible=False)
        self.cInfo.penup()
        self.cInfo.goto(350, -200)
        self.winner = Turtle(visible=False)
        self.winner.color("DarkGoldenrod1")
        self.winner.penup()
        self.winner.speed("fastest")
        self.winner.goto(-235,400)


    """
    Universal function meant to be used whenever the turtle needs to make a left turn. Works for
    the computer as well
    """
    def leftTurn(self, player):
        player.left(90)


    """
    Universal function meant to be used whenever the turtle needs to make a right turn. Works for
    the computer as well
    """
    def rightTurn(self, player):
        player.right(90)


    """
    This function will cause the player or computer to spin out slip backwards
    with no powerups = 2% chance
    with high speed = 5% chance
    with high grip = 0% chance
    """
    def slipNSlide(self, player):
        player.speed("fast")
        player.right(90)
        player.right(90)
        player.right(90)
        player.right(90)
        player.speed("normal")


    def anchor(self):
        if self.pAnchCount > 0:
            self.pAnchor = True
            self.pAnchCount -= 1
        else:
            self.pAnchor = False
            self.pInfo.clear()
            self.pInfo.write("You're out of Anchors!", font=("Arial",12))
   
    def anchorC(self):
        if self.cAnchCount > 0:
            self.cAnchor = True
            self.cAnchCount -= 1
        else:
            self.cAnchor = False
            self.cInfo.clear()
            self.cInfo.write("Computer is out of Anchors!", font=("Arial",12))


    def traction(self):
        if self.pTracCount > 0:
            self.pTraction = True
            self.pTracCount -= 1
        else:
            self.pTraction = False
            self.pInfo.clear()
            self.pInfo.write("You're out of Traction!", font=("Arial",12))


    def tractionC(self):
        if self.cTracCount > 0:
            self.cTraction = True
            self.cTracCount -= 1
        else:
            self.cTraction = False
            self.cInfo.clear()
            self.cInfo.write("Computer is out of Traction!", font=("Arial",12))
   
    def nitrox2(self):
        if self.pBoostCount > 0:
            self.racer.forward(50)
            self.pBoostCount -= 1
        else:
            self.pInfo.clear()
            self.pInfo.write("You're out of boost!", font=("Arial",12))


    def nitrox2C(self):
        if self.cBoostCount > 0:
            self.comp.forward(50)
            self.cBoostCount -= 1
        else:
            self.cInfo.clear()
            self.cInfo.write("Computer is out of boost!", font=("Arial",12))


    """
    Covers the normal movement of both the player's and computer's turtles. Needs to be in the same
    while loop to make sure both turtles move at the same time
    """
    def speedRacer(self):
        super().buildTrack()
        super().startAndFinish()
        super().wetZone()
        while True:
            self.pSlip = float(random())
            self.cSlip = float(random())
            self.cBoost = float(random())
            self.cTrac = float(random())
            self.cAnch = float(random())
            self.myS.onkeypress(self.nitrox2, "n")
            self.myS.onkeypress(self.traction, "t")
            self.myS.onkeypress(self.anchor, "a")
            if (self.cBoost < 0.01):
                self.nitrox2C()
            if (self.cTrac < 0.01):
                self.tractionC()
            if (self.cAnch < 0.01):
                self.anchorC()
            if (self.racer.distance(self.wet1) < 50) and (self.pSlip < 0.05):
                if (self.pTraction == True):
                    pass
                else:
                    granPrix.slipNSlide(self, self.racer)
                    self.racer.backward(10)
            elif (self.racer.distance(self.wet2) < 50) and (self.pSlip < 0.05):
                if (self.pTraction == True):
                    pass
                else:
                    granPrix.slipNSlide(self, self.racer)
                    self.racer.backward(10)
            elif (self.racer.distance(self.wet3) < 50) and (self.pSlip < 0.05):
                if (self.pTraction == True):
                    pass
                else:
                    granPrix.slipNSlide(self, self.racer)
                    self.racer.backward(10)
            elif (self.racer.distance(self.wet4) < 50) and (self.pSlip < 0.05):
                if (self.pTraction == True):
                    pass
                else:
                    granPrix.slipNSlide(self, self.racer)
                    self.racer.backward(10)
            elif (self.pTraction == True) and (self.pTracAct > 0):
                self.racer.forward(randint(1,4))
                self.pTracAct -= 1
            elif (self.cAnchor == True) and (self.cAnchAct > 0):
                self.racer.forward((1))
                self.cAnchAct -= 1
            else:
                self.racer.forward(randint(1,5))
            if (self.racer.xcor() >= -475):
                if self.pCounter == 0:
                    granPrix.leftTurn(self, self.racer)
                    self.pCounter += 1
            if (self.racer.ycor() >= 315):
                if self.pCounter == 1:
                    granPrix.rightTurn(self, self.racer)
                    self.pCounter += 1
            if (self.racer.xcor() >= -275):
                if self.pCounter == 2:
                    granPrix.rightTurn(self, self.racer)
                    self.pCounter += 1
            if (self.racer.ycor() <= -380):
                if self.pCounter == 3:
                    granPrix.leftTurn(self, self.racer)
                    self.pCounter += 1
            if (self.racer.xcor() >= 175):
                if self.pCounter == 4:
                    granPrix.leftTurn(self, self.racer)
                    self.pCounter += 1
            if (self.racer.ycor() >= 170):
                if self.pCounter == 5:
                    granPrix.rightTurn(self, self.racer)
                    self.pCounter += 1
            if (self.racer.xcor() >= 380):
                if self.pCounter == 6:
                    granPrix.rightTurn(self, self.racer)
                    self.pCounter += 1
            if (self.racer.ycor() <= 25):
                if self.pCounter == 7:
                    granPrix.leftTurn(self, self.racer)
                    self.pCounter += 1
            if self.racer.xcor() >= self.finishLine:
                self.winner.write("You Win!", font=('Arial', 50))
                break
            if (self.comp.distance(self.wet1) < 50) and (self.cSlip < 0.02):
                if (self.cTraction == True):
                    pass
                else:
                    granPrix.slipNSlide(self, self.comp)
                    self.comp.backward(10)
            if (self.comp.distance(self.wet2) < 50) and (self.cSlip < 0.02):
                if (self.cTraction == True):
                    pass
                else:
                    granPrix.slipNSlide(self, self.comp)
                    self.comp.backward(10)
            if (self.comp.distance(self.wet3) < 50) and (self.cSlip < 0.02):
                if (self.cTraction == True):
                    pass
                else:
                    granPrix.slipNSlide(self, self.comp)
                    self.comp.backward(10)
            if (self.comp.distance(self.wet4) < 50) and (self.cSlip < 0.02):
                if (self.cTraction == True):
                    pass
                else:
                    granPrix.slipNSlide(self, self.comp)
                    self.comp.backward(10)
            elif (self.pAnchor == True) and (self.pAnchAct > 0):
                self.comp.forward((1))
                self.pAnchAct -= 1
            else:
                self.comp.forward(randint(1, 5))
            if (self.comp.xcor() >= -425):
                if self.cCounter == 0:
                    granPrix.leftTurn(self, self.comp)
                    self.cCounter += 1
            if (self.comp.ycor() >= 280):
                if self.cCounter == 1:
                    granPrix.rightTurn(self, self.comp)
                    self.cCounter += 1
            if (self.comp.xcor() >= -325):
                if self.cCounter == 2:
                    granPrix.rightTurn(self, self.comp)
                    self.cCounter += 1
            if (self.comp.ycor() <= -420):
                if self.cCounter == 3:
                    granPrix.leftTurn(self, self.comp)
                    self.cCounter += 1
            if (self.comp.xcor() >= 220):
                if self.cCounter == 4:
                    granPrix.leftTurn(self, self.comp)
                    self.cCounter += 1
            if (self.comp.ycor() >= 125):
                if self.cCounter == 5:
                    granPrix.rightTurn(self, self.comp)
                    self.cCounter += 1
            if (self.comp.xcor() >= 315):
                if self.cCounter == 6:
                    granPrix.rightTurn(self, self.comp)
                    self.cCounter += 1
            if (self.comp.ycor() <= -25):
                if self.cCounter == 7:
                    granPrix.leftTurn(self, self.comp)
                    self.cCounter += 1
            if self.comp.xcor() >= self.finishLine:
                self.winner.write("Computer Wins!", font=('Arial', 50))
                break


"""
This class creates the screen area of the game. It will also display the general rules for the game,
and includes a button that the player can press when they are ready to start. The parameters for the
player's and computer's turtles will also be set here
"""
class setup(granPrix):
    def ruleBook(self):
        self.myS = Screen()
        self.myS.listen() #screen will pay attention to any key press
        self.myS.setup(width = 1500, height = 1000)
        self.myS.title("Turtle Gran Prix")
        self.rules = Turtle()
        self.rules.hideturtle()
        self.rules.penup()
        self.rules.goto(0,0)
        self.rules.write("""Welcome to the Turtle Gran Prix!
               
           
           
           
                Rules:
                You may freely choose the color of your turtle
                It's a race between you and the computer
                No Worries, your Turtle will move automatically
                Nitrox2 - Press 'n' for a Speed boost over a Set Distance - 3 uses
                Maximum Traction - Press 't' for a Low Chance of Spinning out in Wet Zones, speed will be decreased outside of Wet Zones - 3 uses
                Anchor - Press 'a' to Decrease Opponent's speed for a set distance - 3 uses
                If you happen to gain a powerup when you have not used one yet, it will be replaced. Use em or lose em!
                Check the bottom of the screen to see if you have a powerup ready, and use p to activate
               
           
           
           
                Press any key when You're Ready!""", align="center", font=('Arial', 12))
        self.myS.onkeypress(self.setStats)
   
    def setStats(self):
        self.rules.clear()
        self.racer = Turtle(visible=False)
        self.racer.shape("turtle")
        self.racer.color("red")
        self.racer.speed("fastest")
        self.racer.penup()
        self.racer.goto(-700,20)
        self.racer.pendown()
        self.racer.showturtle()
        self.racer.speed("normal")
        self.compName = "Computer"
        self.cPaint = randint(1,3)
        self.comp = Turtle(visible=False)
        self.comp.shape("turtle")
        self.comp.speed("fastest")
        if self.cPaint == 1:
            self.comp.color("thistle")
        elif self.cPaint == 2:
            self.comp.color("DarkGrey")
        elif self.cPaint == 3:
            self.comp.color("magenta4")
        self.comp.penup()
        self.comp.goto(-700,-20)
        self.comp.pendown()
        self.comp.showturtle()
        self.comp.speed("normal")
        super().speedRacer()


game = setup()
game.ruleBook()
game.myS.mainloop()