import DesmosKiller as main
def func(x):
    return (2*(x**2)) + (5*x) + 5

# main.generate_array_then_graph(-100,100,func,1)
main.graph([-100,-50,0,50,100],[func(-100),func(-50),func(0),func(50),func(100)],"y = 2x^2 + 5x + 5")
main.show()