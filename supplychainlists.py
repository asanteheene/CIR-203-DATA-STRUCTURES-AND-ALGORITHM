route_list =['Maseno','Transnzoia','Wajir','Lamu','Taita-Taveta','Kisumu','Nairobi','Narok','Vihiga','Bungoma']
print(route_list,"\n")

route_list.append('Samburu')
print("Route list after appending Samburu:", route_list,"\n")

route_list.remove('Vihiga')
print("Route list after removing Vihiga:", route_list,"\n")

route_list.sort()
print(route_list)
print("Route list after sorting:", route_list,"\n")

route_list.reverse()
print(route_list)
print("Route list after reversing:", route_list,"\n")

count_n_routes = sum(route.startswith('N') for route in route_list)
print(count_n_routes)
print("Routes longer than 10 characters:",count_n_routes,"\n")

long_routes = [route for route in route_list if len(route) > 10]
print(long_routes)
print("Routes longer than 10 characters:", long_routes,"\n")






