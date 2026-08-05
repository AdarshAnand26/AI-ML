import matplotlib.pyplot as plt
# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# plt.plot(x,y)
# plt.show()

# Movies Data
# Oscar Winner Movies
# oscar_movies = [
#     "The Dark Knight", 
#     "The Hurt Locker",  
#     "The King's Speech", 
#     "The Artist",     
#     "Argo"
# ]

oscar_years = [2008, 2009, 2010, 2011, 2012]
oscar_revenue = [1005, 170, 427, 133, 232]  # in $M

# plt.plot(oscar_years, oscar_revenue)
# plt.title("Oscar Years vs Revenue(in $M)")
# plt.xlabel("Years")
# plt.ylabel("Revenue(in $M)")
# plt.show()

# Plot multiple
# Non-Oscar Winner Movies
non_oscar_movies = ["Slumdog Millionaire","Avatar","Inception","Hugo","Lincoln"]
non_oscar_years = [2008, 2009, 2010, 2011, 2012]
non_oscar_revenue = [378, 2788, 829, 185, 275]  # in $M

plt.plot(oscar_years, oscar_revenue, label="Oscar Winners")
plt.plot(non_oscar_years, non_oscar_revenue, label="Non-Oscar Winners")
plt.title("Years vs Revenue(in $M)")
plt.xlabel("Years")
plt.ylabel("Revenue(in $M)")
plt.legend()
plt.show()
# plt.legend(loc="upper right")
# plt.legend(loc="upper left")
# plt.legend(loc="center")