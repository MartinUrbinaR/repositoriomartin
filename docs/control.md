# Introduccion al control
Martin Urbina Revuelta

Introduccion a la mecatronica

fecha: 23/10/26

Se usan formulas para calcular el error(distancia entre la cual esta el carro y el punto donde debería estar en cierto momento) y cuanto tiene que moverse el carro para poder llegar a su destino sin pasar de largo

# Objetivos
Poder usar las diferentes formulas al calcular el error para tener un valor mas acertado

# Alcance
Se puede usar para cualquier maquina que se mueva de manera automática siguiendo instrucciones 



# Realizacion
Kp donde p = proporcional
u(t)= Kp e(t)+Ki/e(t)dt+Kd(de(t)/dt)
error = setpoint = medida
p= Kp*error

Ki donde I = integral
integral= integral+error*dt
float I=Ki*integral

Kd donde d = derivada
derivada = (error-error_anterior)/dt
float D=Kd*derivada

v=p+I+D
v = que tanta fuerza hay que dar al motor 