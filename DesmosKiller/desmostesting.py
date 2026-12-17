import DesmosKiller as main
def func(x):
    return (2*(x**2)) + (5*x) - 2555

x,y = main.generate_arrays(-100,100,func,100)
main.graph(x,y, scatter=False)
main.show()