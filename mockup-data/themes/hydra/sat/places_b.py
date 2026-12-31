# the second half of the characters: python3 places_b.py OUT [q] name...
import sat, places; from sat import *; from places import *
P = places.P; P.clear(); run = places.run; bez, arc, Rz, noise2 = places.bez, places.arc, places.Rz, sat.noise2

if __name__ == '__main__': run()
