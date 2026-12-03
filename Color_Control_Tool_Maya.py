import maya.cmds as cmds

#recognizes selected nurbcurve, enable overrides & color
def changeColor(i):
    sel = cmds.ls(selection=True,objectsOnly=True)#refs current selection
    for obj in sel: #loop selection
        cmds.setAttr(obj + ".overrideEnabled",1)#enable color display override
        cmds.setAttr(obj + ".overrideColor",i)
        
#checks if any other window is open & closes them
def MiaColorTool(): #creates tool
    if cmds.window("ColorTool",exists=True):
        cmds.deleteUI("ColorTool")
        
    #create grid layout for window here; cell width, number of column & rows 
    cmds.window("ColorTool",title="Color Changer",sizeable=True)        
    cmds.gridLayout(cw=30,nc=7,nr=3)
     
    #set color RGB value, width & height. press color based on color slider of nurbcurve, 
    #color swatches here
    cmds.canvas("colorSwatchWhite",rgbValue=(1,1,1),width=20,height=20,pc="changeColor(16)")
    cmds.canvas("colorSwatchGrey",rgbValue=(0.5,0.5,0.5),width=20,height=20,pc="changeColor(0)")
    cmds.canvas("colorSwatchPink",rgbValue=(1,0,1),width=20,height=20,pc="changeColor(9)")
    cmds.canvas("colorSwatchYellow",rgbValue=(1,1,0.1),width=20,height=20,pc="changeColor(17)")
    cmds.canvas("colorSwatchGreen",rgbValue=(0.1,0.8,0.1),width=20,height=20,pc="changeColor(7)")
    cmds.canvas("colorSwatchBlue",rgbValue=(0.1,0,0.9),width=20,height=20,pc="changeColor(5)")
    cmds.canvas("colorSwatchRed",rgbValue=(0.9,0,0),width=20,height=20,pc="changeColor(13)")
    cmds.canvas("colorSwatchTeal",rgbValue=(0,0.8,0.5),width=20,height=20,pc="changeColor(19)")
    cmds.canvas("colorSwatchGreen2",rgbValue=(0.1,0.6,0.3),width=20,height=20,pc="changeColor(23)")
    cmds.canvas("colorSwatchRed2",rgbValue=(0.7,0,0.4),width=20,height=20,pc="changeColor(31)")
    cmds.canvas("colorSwatchBrown",rgbValue=(0.6,0.3,0.2,),width=20,height=20,pc="changeColor(10)")
    cmds.canvas("colorSwatchPurple",rgbValue=(0.4,0,0.8),width=20,height=20,pc="changeColor(8)")
    cmds.canvas("colorSwatchBlack",rgbValue=(0,0,0),width=20,height=20,pc="changeColor(1)")
    
    cmds.window("ColorTool", edit=1,wh=(180,64))#color dimension  
    cmds.showWindow("ColorTool") #displays tool
        
MiaColorTool()#runs & opens

#watched & references this tutorial on youtube: https://youtu.be/3GnpA2NpUh8?si=7vXmXp5pHO8ymY-T 
#tweaked any bugs through google search & documentation