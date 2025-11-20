%matplotlib qt
import numpy as np   
import matplotlib.pyplot as plt   
import matplotlib.animation as animation  
from scipy import constants
from matplotlib.patches import Circle

#define all constants
G = constants.G #Gravitational Constant
kb = constants.k #Boltzman constant
c = constants.c #Speed of light in a vacuum
hbar = constants.hbar #Reduced Planks constant

steps = 100 #How many steps the animation will take
time_step = 1e93 #How much time passes per step in the animation
M0 = 8.21e36 #kg (Mass of Sag A*) Initial Mass

#Set up empty arrays which we will fill with updated values for each term to create the animation
M = np.zeros(steps) 
T = np.zeros(steps)
P = np.zeros(steps)
dM = np.zeros(steps)
time = np.arange(steps) * time_step *0.000000031688739
M[0] = M0 #Initial mass

#Calculate the values
def Hawking_values(M):
    T = (hbar*c**3)/(8*np.pi*G*M*kb) #Hawking Temperature
    dM = -(hbar*c**4)/(15360*np.pi*G**2*M**2) #Change in mass
    Time = (5120*np.pi*G**2*M**3)/(hbar*c**4)*0.000000031688739 #Lifetime of black hole
    return T, dM, Time

def Swartzchild_Radius(M):
    return (2*G*M)/c**2

for i in range(steps - 1):
    T[i], dM[i], Time = Hawking_values(M[i])
    M[i+1] = M[i] + dM[i] * time_step
    if M[i+1] <= 0:
        M[i+1] = 0
        break

T[-1], _ , _= Hawking_values(M[-1] if M[-1] > 0 else 1e-20)

#Graph showing Mass against time
fig, (ax1, ax2, ax3) = plt.subplots(3,1,figsize=(10, 12))
plt.tight_layout(pad=5.0)

ax2.set_xlim(0, time[-1])
ax2.set_ylim(0, M0*1.1)
ax2.set_xlabel("Time (years)",fontsize = 17)
ax2.set_ylabel("Mass (kg)",fontsize = 17)
ax2.set_title("Mass of a black hole evaporating over time due to Hawking radiation",fontsize = 17)
ax2.title.set_color('white')
fig.patch.set_facecolor('black')      # Figure background
ax2.set_facecolor('black')             # Axes background
ax2.tick_params(colors='white', labelsize=15)   # tick labels + tick marks
ax2.xaxis.label.set_color('white')
ax2.yaxis.label.set_color('white')#
ax2.set_xlim(0,1.75e87)
ax2.xaxis.get_offset_text().set_fontsize(14)
ax2.yaxis.get_offset_text().set_fontsize(14)

for spine in ax2.spines.values():
    spine.set_color('white')

#Set inital line element (starts empty and updates over time)
line, = ax2.plot([] ,[])
point, = ax2.plot([] ,[] ,'ro')

#Graph showing temperature with time
ax3.set_xlim(0,1.75e87)
ax3.set_ylim(0, np.nanmax(T[np.isfinite(T)][:-1]) * 1.1)
ax3.set_title("Hawking temperature of a black hole as it evaporates over time", fontsize = 17)
ax3.title.set_color('white')
ax3.set_xlabel("Time(years)", fontsize = 17)
ax3.set_ylabel("Temperature (Celcius)", fontsize = 17)
ax3.set_facecolor('black')             # Axes background
ax3.tick_params(colors='white',  labelsize=15)   # tick labels + tick marks
ax3.xaxis.label.set_color('white')
ax3.yaxis.label.set_color('white')
ax3.xaxis.get_offset_text().set_fontsize(14)
ax3.yaxis.get_offset_text().set_fontsize(14)#

for spine in ax3.spines.values():
    spine.set_color('white')
line_temp, = ax3.plot([], [])
point_temp, = ax3.plot([], [], 'ro')

#Graph showing visualisation of black hole
ax1.set_xlim(-1,1)
ax1.set_ylim(-1,1)
ax1.set_aspect("equal")
ax1.set_title("Visualisation of black hole",fontsize = 17)
ax1.title.set_color('white')
ax1.axis("off")
ax1.set_facecolor('black')             # Axes background
ax1.tick_params(colors='white',  labelsize=15)   # tick labels + tick marks
ax1.xaxis.label.set_color('white')
ax1.yaxis.label.set_color('white')
ax1.xaxis.get_offset_text().set_fontsize(14)
ax1.yaxis.get_offset_text().set_fontsize(14)
for spine in ax1.spines.values():
    spine.set_color('white')

swartz_rad_init = Swartzchild_Radius(M0)
circle = Circle((0,0), radius = 0.5, color = 'white')
ax1.add_patch(circle)




#Clear graph before animation starts
def init():
    line.set_data([],[])
    point.set_data([],[])
    
    line_temp.set_data([],[])
    point_temp.set_data([],[])
    
    circle.set_radius(0.5)
    return line, point, line_temp, point_temp, circle

#Updates the graph every frame with the respective point in the matrixes we created
def update(frame):
    #Mass Updating, creating a plot of points and a line which follows
    line.set_data(time[:frame], M[:frame])
    point.set_data(time[:frame-1],M[:frame-1])
    
    #Black hole animation updating, reducing radius as mass decreses
    Swartz_rad = Swartzchild_Radius(M[frame])
    scale_factor = 0.5 / swartz_rad_init
    circle.set_radius(Swartz_rad * scale_factor)
    
    #Temperature Updating, creating a plot of points and a line which follows
    line_temp.set_data(time[:frame], T[:frame])
    point_temp.set_data(time[:frame-1],T[:frame-1])
    
    return line, point, line_temp, point_temp, circle

#Animate
ani = animation.FuncAnimation(fig, update, frames=steps, init_func=init, blit=False, interval=50, repeat=False)
plt.show()

