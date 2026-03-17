import numpy as np

def heat_conduction_analysis():
    try:
        L=float(input("Length of plate in X direction in meter:"))
        W=float(input("Width of plate in Y direction in meter:"))
        nx=int(input("Grid point in X direction (Excluding surface point):"))
        ny=int(input("Grid point in Y direction (Excluding surface point):"))
        T1=float(input("Enter T1 (Left , Right , Bottom side temperature in degree C):"))
        T2=float(input("Enter T2 (Top side temperature in degree C):"))

    except ValueError:
        print("Invalid input Please Enter the numbers")
        return

    dx=L/(nx+1)
    dy=W/(ny+1)

    print("Analyzing the FDM solution....")

    T = np.zeros((ny , nx))
    dy2, dx2 = dy**2, dx**2
    den = 2 * (dx2 + dy2)
    min_error=1e-4
    error=1.0
    count=0
    max_count=10000

    while error>min_error and count<max_count:
        T_old=T.copy()
        for i in range(ny):
            for j in range(nx):
                T_L = T1 if j==0 else T[i , j-1]
                T_R = T1 if j==nx-1 else T_old[i , j+1]
                T_B = T1 if i==0 else T[i-1 , j]
                T_T = T2 if i==ny-1 else T_old[i+1 , j]

                T[i, j] = (dy2 * (T_R + T_L) + dx2 * (T_T + T_B)) / den
        error=np.max(np.abs(T_old-T))
        count+=1

    print("Analyzing the Exact solution.....")  
    X_value = np.linspace(dx , L-dx , nx)
    Y_value = np.linspace(dy , W-dy , ny) 
    X , Y = np.meshgrid(X_value , Y_value)  

    theta = np.zeros((ny , nx))  

    def sinh_ratio(y , w , l , n_value):
        a = n_value*(np.pi)/l
        return np.exp(a*(y-w))*(1-np.exp(-2*a*y))/(1-np.exp(-2*a*w))+1e-10

    terms=100
    for n in range(1 , terms+1):
        numerator = ((-1)**(n+1))+1
        coefficient = numerator/n

        if coefficient == 0:
            continue

        sin_part = np.sin((n*(np.pi)*X)/L)
        sinh_part = sinh_ratio(Y , W , L , n)

        theta += (2/np.pi)*coefficient*sin_part*sinh_part

    T_exact = T1 + theta*(T2-T1)

    error_matrix = np.abs(T - T_exact)

    np.savetxt("FDM.csv", T, delimiter=",", fmt='%.2f')
    np.savetxt("Exact.csv", T_exact, delimiter=",", fmt='%.2f')
    np.savetxt("Error.csv", error_matrix, delimiter=",", fmt='%.4f')
    print("Data is saved in CSV file")

   # print("FDM Result:")
   # print(np.round(T , 2))
   # print("Exact solution:")
   # print(np.round(T_exact , 2))
   # print("Error Matrix (|FDM - Exact|):")
   # print(np.round(error_matrix , 4)) 

heat_conduction_analysis()