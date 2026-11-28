#<p>Write a function `reschedule(routes, index, new_time)` in 'train_timetable.py' that returns a new `routes` tuple in which only the route at that index has the new departure time. If the index is not valid, print 'Invalid route number' and return `routes` unchanged. Print the old and new tuples to show the change. Constraint: Do not assign to a tuple; convert with `list()` and back with `tuple()`.</p>


def reschedule(routes, index, new_time):
    if index < 0 or index >= len(routes):
        print("Invalid route number")
        return routes

    route_list = list(routes)
    
    old_time = route_list[index][2]
    route_list[index] = (
        route_list[index][0],
        route_list[index][1],
        new_time
    )

    new_routes = tuple(route_list)

    print("Old routes:", routes)
    print("New routes:", new_routes)

    return new_routes


# Example
routes = (
    ("Ahmedabad", "Surat", "09:00 AM"),
    ("Rajkot", "Vadodara", "10:30 AM"),
    ("Mumbai", "Ahmedabad", "12:00 PM")
)

routes = reschedule(routes, 1, "11:00 AM")
