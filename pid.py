class PID:

    def __init__(self,kp,ki,kd):

        self.kp=kp
        self.ki=ki
        self.kd=kd

        self.integral = 0.0

    def update (self,target,angle,angluar_velocity,dt):

        # Calculate error 
        error = target - angle

        # Proportional term 
        P = self.kp*error 

        # Integral term 
        self.integral += error*dt 
        I = self .ki*angluar_velocity

        # Derivate term 
        D = -self.kd*angluar_velocity

        # Total PID Output
        torque = P+I+D

        return torque 

    