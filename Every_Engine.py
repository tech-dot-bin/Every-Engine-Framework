stage:

    actor Every_Engine:
        number_notation_suffix = [ "", "Thousand", "Million", "Billion", "Trillion", "Quadrillion", "Quintillion", "Sextillion", "Septillion", "Octillion", "Nonillion", "Decillion", "Undecillion", "Duodecillion", "Tredecillion", "Quattourecillion", "Quindecillion", "Sedecillion", "Septencillion", "Octodecillion", "Novendecillion", "Vigintillion", "Unvigintillion", "Duovigintillion", "Tresvigintillion", "Quattovigittilion", "Quinvigitillion", "Sesvigintillion", "Septemvigintillion", "Octovigintillion", "Novemvigintillion", "Trigintillion", "Untrigintillion", "Duatrigintillion", "Trestrivigintillion", "Quattuortrigintillion", "Quintrigintillion", "Sestrigintillion", "Septrigintillion", "Octotrigintillion", "Noventrigintillion", "Quadragintillion" ]
        version = "1.0.0"
        language = "English"
        engine_env = "developmnt"
        debugging = False
        engineEditor = False
        delta_time = 0
        B64_CHARS = list("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/")

        def initialize():
            #Initializes Every Engine
            number_notation_suffix = [ "", "Thousand", "Million", "Billion", "Trillion", "Quadrillion", "Quintillion", "Sextillion", "Septillion", "Octillion", "Nonillion", "Decillion", "Undecillion", "Duodecillion", "Tredecillion", "Quattourecillion", "Quindecillion", "Sedecillion", "Septencillion", "Octodecillion", "Novendecillion", "Vigintillion", "Unvigintillion", "Duovigintillion", "Tresvigintillion", "Quattovigittilion", "Quinvigitillion", "Sesvigintillion", "Septemvigintillion", "Octovigintillion", "Novemvigintillion", "Trigintillion", "Untrigintillion", "Duatrigintillion", "Trestrivigintillion", "Quattuortrigintillion", "Quintrigintillion", "Sestrigintillion", "Septrigintillion", "Octotrigintillion", "Noventrigintillion", "Quadragintillion" ]
            version = "1.0.0"
            language = "English"
            engine_env = "development"
            debugging = False
            engineEditor = False
            # hitboxes = [  ]
            # inGameLoop = [  ] 
            # physicsBodies = [ [ 0, 0, Every_Engine ] ]
            # example [ [Ball, hitboxes[1], Physics] ]
            hide()

        def number_notation(n):
            # Adds a notation and makes number look smaller, good for coockie clicking games. Example: Every_Engine.number_notation(12340000) -> 12.34 Million
            powerOf100 = 0
            sccaled = 0
            notation = ""
            rounding_factor = 0
            response = ""
            digitcount = 0
            powerOf100 = Math.floor(Math.log(n * 1.0000001) / 3)
            if powerOf100 > 40: 
                notation = "Index bigger than 40."
            notation = number_notation_suffix[powerOf100]
            scaled = n / Math.pow10(powerOf100 * 3)
            digitcount = Math.floor(Math.log(scaled * 1.0000001)) + 1
            rounding_factor = Math.pow10(4 - digitcount)
            scaled = Math.floor(scaled * rounding_factor) / rounding_factor
            response = concat(scaled, " ")
            if powerOf100 == 1: 
                response = concat(Math.floor(scaled), " ")
            response = concat(response, notation)
            # for debug
            # showVariable(ref scaled) # for debug
            # showVariable(ref powerOf100) # for debug
            # showVariable(ref notation) # for debug
            # showVariable(ref digitcount) # for debug
            # showVariable(ref response) # for debug
            return response

        def ver():
            # return the version of the engine
            return "version: " + version
            # def create_physics_body(body):
            #     body.physics.collisionShape = "polygon"
            #     body.physics.isCollides = True
            # def create_physics_layer(body, hitbox):
            #     body.physics.collisionShape = "polygon"
            #     body.physics.isCollides = True
            #     hitboxes.append(hitbox)

        def clamp(v, mn, mx):
            # if a value is bigger than the maximum amount it sets it to the maximum amount and if it is smaller than the minimum it sets it to the minimum
            if v > mx: 
                v = mx
            if v < mn: 
                v = mn
            return v

        def get_distance(x1, y1, x2, y2):
            # Calculates the distance beetwen two points
            return Math.sqrt(((x2 - x1) * (x2 - x1)) + ((y2 - y1) * (y2 - y1)))

        def get_actor_distance(actor1, actor2):
            #Calculates distance between two actors
            return get_distance(actor1.x, actor1.y, actor2.x, actor2.y)

        def get_angle(x1, y1, x2, y2):
            # gets the angle in RAD from a point to another
            return Math.atan2(y2 - y1, x2 - x1)

        def rad_to_deg(rad):
            # Converts Rad to Degrees(aka the system used by heading)
            return Math.round(rad * (180 / Math.PI))

        def deg_to_rad(deg):
            # Converts Degrees to Rad, useful for log, sqrt and other mathemathical functions
            return Math.round(deg * (Math.PI / 180))

        def get_midpoint(x1, y1, x2, y2):
            #Gets the midpoint between two cordonates
            return [ Math.round((x1 + x2) / 2), Math.round((y1 + y2) / 2) ]

        def reflect_angle(angle):
            # Says the reflection angle, useful for physics simulations
            return angle * -1

        def negation(n):
            # Transforms a negative number into a positive number and a positive number into a negative number
            return n * -1

        def magnitude(x, y):
            # Finds the distance between y0 x0 and the point given to it
            return Math.sqrt(x * x + y * y)

        def sign(n):
            # Says if a number is null, negative or positive
            if n == 0: 
                return 0
            if n > 0: 
                return 1
            return -1

        def wrap(val, minim, maxim):
            # if a valuea is bigger than the maximum it sets it to the minimum
            if val > maxim: 
                val = minim
                # min si max sunt nume de variabile illegale, cred ca o sa ajung la puscarie XD
            return val

        def fract(n):
            # it tels you the decimals. for example if you give it 4.21 it will return 0.21
            return n - Math.floor(n)
            # def ping_pong(var, lenght, delay):
            #     # creed ca va merge doar ping_pong(ref variabila1, 10) nu merge asa... iar nu are cum sa creeze noi variabile de ficeare data in stage deci.....
            #     minim = 0 - lenght
            #     maxim = 0 + lenght
            #     flip = 1
            #     var = 0
            #     showVariable(ref var)
            #     while True: 
            #         if flip == 1: 
            #             var += 1
            #         else: 
            #             var -= 1
            #         if (var == minim) or (var == maxim): 
            #             flip = negation(var)
            #         wait(delay) TODO fix with frame threading

        def is_between(minim, n, maxim):
            # Checks if a number is between the minimum and maximum requirment
            if (n < maxim) and (n > minim): 
                return True
            return False

        def nearest_multiplier(val, multiple):
            # Returns the nearest multiple
            return multiple * Math.round(val / multiple)

        def array_sum(l):
            # It does what it says
            listsum = 0
            for i in range(len(l)): 
                listsum += l[i]
            return listsum

        def array_contains(l, el):
            # Checks if an array contain an element
            for i in range(len(l)): 
                if l[i] == el: 
                    return True
            return False

        def where_array_contains(l, el):
            # Returns where the array contains an element, if it exists
            for i in range(len(l)): 
                if l[i] == el: 
                    return i
            return False

        def array_insert_unique(l, el):
            # Inserts an element only if it is unique(aka isn`t in the list)
            unique = True
            workaroundlist = [  ]
            workaroundlist = l
            for i in range(len(l)): 
                if l[i] == el: 
                    unique = False
            if unique == True: 
                workaroundlist.append(el)
            l = workaroundlist
            return l

        def advanced_random(l):
            # it is an advanced random in which you give it the chances [25, 75] and it returns the index that one, if the 25% wins it returns 0
            winner = [  ]
            randomnr = 0
            while (not len(winner) == 0) or (not len(winner) == 2): 
                winner = [  ]
                for i in range(len(l)): 
                    randomnr = randrange(1, 100)
                    if randomnr <= l[i]: 
                        winner.append(i)
            return winner

        def element_swap(l, i1, i2):
            # It swaps two elements
            temp1 = 0
            temp2 = 0
            temp1 = l[i1]
            temp2 = l[i2]
            l[i1] = temp2
            l[i2] = temp1
            return l

        def array_invert(l):
            # It reverses an array, for example for example if you give it the array [1, 2, 3] it returns [3, 2, 1]
            i = len(l) - 1
            inverted = [  ]
            while i >= 0: 
                inverted.append(l[i])
                i -= 1
            return inverted

        def array_diff(l1, l2):
            # It says the differences from two arrays
            hasSeen = False
            diff = [  ]
            for i in range(len(l1)): 
                for j in range(len(l2)): 
                    if l1[i] == l2[j]: 
                        hasSeen = True
                if hasSeen == False: 
                    diff.append(l1[i])
                hasSeen = False
            i = 0
            j = 0
            for i in range(len(l2)): 
                for j in range(len(l1)): 
                    if l2[i] == l1[j]: 
                        hasSeen = True
                    j += 1
                if hasSeen == False: 
                    diff.append(l2[i])
                hasSeen = False
                i += 1
            return diff

        def array_intersect(l1, l2):
            #it says the elements that the arrays have in common
            diff = [  ]
            for i in range(len(l1)): 
                for j in range(len(l2)): 
                    if l1[i] == l2[j]: 
                        diff.append(l1[i])
            return diff

        def count_occurrences(l, v):
            # It counts how many times a element apears in an list
            occurrences = 0
            for i in range(len(l)): 
                if l[i] == v: 
                    occurrences += 1
            return occurrences

        def is_number(v):
            # It checks if a value is a number
            v = Math.abs(v)
            v += 1
            test = v / v
            if test == 1: 
                return True
            return False

        def is_int(v):
            # It checks if a value is int
            if is_number(v): 
                if (v - Math.floor(v)) == 0: 
                    return True
                return False
            return False

        def is_double(v):
            # It checks if a number si a double(or a float if you prefer calling double float)
            if is_number(v): 
                if (v - Math.floor(v)) != 0: 
                    return True
                return False
            return False
            # def is_list(v):
            #     v.append("testing bro")
            #     for i in range(len(v)):
            #         if v[i] == "testing bro":
            #             return True
            #         i += 1
            #     return False TODO fa functia sa mearga

        def is_string(v):
            # It checks if a value is a string
            if is_number(v): 
                return False
            return True

        def timestamp():
            # It gives an timestamp with the year, month, day, hour, minute, second
            timestamplist = [ Date.getFullYear(), Date.getMonth(), Date.getDay(), Date.getHours(), Date.getMinutes(), Date.getSeconds() ]
            return timestamplist

        def lerp(a, b, t):
            # It finds the point between a and b at the procent t
            return a + (b - a) * t

        def camera_shake(intensity, timp, delay, zoom):
            # it shakes the camera
            if zoom != "default": 
                camera.zoom = zoom
            while timp > 0: 
                camera.x += intensity
                timp -= delay / 2
                camera.y += intensity
                intensity = negation(intensity)
                wait(delay)
                timp -= delay / 2
            if sign(intensity) == -1: 
                camera.x += Math.abs(intensity) / 2
                camera.y += Math.abs(intensity) / 2
            else: 
                camera.x += negation(intensity) / 2
                camera.y += negation(intensity) / 2

            if zoom != "default": 
                camera.zoom = 100

        def array_shuffle(l):
            # it shuffles an array, duh
            random1 = 0
            random2 = 0
            temp1 = 0
            temp2 = 0
            for i in range(len(l)): 
                random1 = randrange(0, len(l))
                random2 = randrange(0, len(l))
                temp1 = l[random1]
                temp2 = l[random2]
                l[random1] = temp2
                l[random2] = temp1
            return l

        def is_off_screen(xpos, ypos):
            # checks if something is not on the screen
            if (xpos > 320) or (xpos < -320) or (ypos > 180) or (ypos < -180): 
                return True
            return False

        def bubble_sort(l):
            # well, it is a sorting algoritm
            n = len(l)
            for i in range(n): 
                for j in range(0, n - i - 1): 
                    if l[j] > l[j + 1]: 
                        element_swap(l, j, j + 1)
            return l

        def insertion_sort(l):
            # another sorting algorithm, better if your list is half sorted
            for i in range(1, len(l)): 
                key = l[i]
                j = i - 1
                while j >= 0 and key < l[j]: 
                    l[j + 1] = l[j]
                    j -= 1
                    l[j + 1] = key
            return l

        def selection_sort(l):
            # yet another sorting algorithm, I really can`t get enough of these thing
            for i in range(len(l)): 
                min_idx = i
                for j in range(i + 1, len(l)): 
                    if l[min_idx] > l[j]: 
                        min_idx = j
                element_swap(l, i, min_idx)
            return l

        def binary_search(l, target):
            # The fastest way to search a list, yeah, fastest
            low = 0
            high = len(l) - 1
            while low <= high: 
                mid = Math.floor((low + high) / 2)
                if l[mid] == target: 
                    return mid
                else: 
                    if l[mid] < target: 
                        low = mid + 1
                    else: 
                        high = mid - 1


            return -1

        def char_at(text, index):
            # it gives you the char of an string that you asked for
            temp_list = list(text)
            return temp_list[index]

        def substr(text, start, end):
            # well, it gives you how much of the string you want, pshyhopat
            lista = list(text)
            result = 0
            for i in range(start, end):
                if i < len(lista):
                    result = concat(result, lista[i])
            return result

        def substr_list(lista, start, end):
            # does the exact same thing as the one above but for lists
            new_list = []
            stops = 0
            limit = len(lista)
            if end < limit:
                stops = end
            else:
                stops = limit
                
            for i in range(start, stops):
                new_list.append(lista[i])
            return new_list

        def string_invert(text):
            # it  inverts an string
            lista = list(text)
            lista = array_invert(lista)
            result = ""
            for j in range(len(lista)):
                result = concat(result, lista[j])
            return result

        def encrypt(text, key):
            # whoah, you can encrypt smth in logiscool!?
            lista = list(text)
            encrypted = ""
            limit = 128
            for c in lista:
                old_code = ord(c)
                new_code = (old_code + key) % limit
                encrypted = concat(encrypted, chr(new_code))
            return encrypted

        def decrypt(text, key):
            # just decrypts what you encrypted, you can not read the name?
            return encrypt(text, negation(key))

        def find_index(lista, target):
            # O căutare simplă pentru liste nesortate (cum e B64_CHARS)
            for i in range(len(lista)):
                if lista[i] == target:
                    return i
            return -1

        def b64_encode(text):
            # An base 64 encoder
            lista = list(text)
            numere = []
            for char in lista:
                numere.append(ord(char))

            padd = len(numere) % 3
            if padd == 1:
                numere.append(0)
                numere.append(0)
            else:
                if padd == 2:
                    numere.append(0)
                    
            out = ""
            for i in range(0, len(numere), 3):
                # 2^16 = 65536, 2^8 = 256
                n = (numere[i] * 65536) + (numere[i+1] * 256) + numere[i+2]
                
                i1 = Math.floor(n / 262144) % 64
                i2 = Math.floor(n / 4096) % 64
                i3 = Math.floor(n / 64) % 64
                i4 = n % 64
                
                out = concat(out, B64_CHARS[i1])
                out = concat(out, B64_CHARS[i2])
                out = concat(out, B64_CHARS[i3])
                out = concat(out, B64_CHARS[i4])
            if padd == 1:
                out = substr(out, 0, len(list(out)) - 2)
                out = concat(out, "==")
            else:
                if padd == 2:
                    out = substr(out, 0, len(list(out)) - 1)
                    out = concat(out, "=")
                    
            return out

        def b64_decode(encoded_text):
            # an base64 decoder, obiusly, why encode if can not decode?
            clean_list =  list(encoded_text)
            temp_list = []
            padding = 0
            
            for char in clean_list:
                if char == "=":
                    padding += 1
                else:
                    idx = Every_Engine.find_index(B64_CHARS, char)
                    temp_list.append(idx)
            rezultat_final = ""
            for i in range(0, len(temp_list), 4):
                n = (temp_list[i] * 262144) + (temp_list[i+1] * 4096)
                if i + 2 < len(temp_list):
                    n += (temp_list[i+2] * 64)
                if i + 3 < len(temp_list):
                    n += temp_list[i+3]
                char1 = Math.floor(n / 65536) % 256
                char2 = Math.floor(n / 256) % 256
                char3 = n % 256
                rezultat_final = concat(rezultat_final, chr(char1))
                if i + 2 < len(temp_list):
                    rezultat_final = concat(rezultat_final, chr(char2))
                if i + 3 < len(temp_list):
                    rezultat_final = concat(rezultat_final, chr(char3))
                    
            return rezultat_final

        def stable_sort(lista):
            # another sorting algorithm, you are welcome :)
            if len(lista) <= 1:
                return lista
            
            middle = Math.floor(len(lista) / 2)
            left = Every_Engine.stable_sort(substr_list(lista, 0, middle))
            right = Every_Engine.stable_sort(substr_list(lista, middle, len(lista)))
            
            return merge(left, right)

        def merge(stanga, dreapta):
            # an helper to my lovely sorting algorithms 
            rezultat = []
            i = 0
            j = 0
            while i < len(stanga) and j < len(dreapta):
                if stanga[i] <= dreapta[j]:
                    rezultat.append(stanga[i])
                    i += 1
                else:
                    rezultat.append(dreapta[j])
                    j += 1
            extinde(rezultat, substr_list(stanga, i, len(stanga)))
            extinde(rezultat, substr_list(dreapta, j, len(dreapta)))
            return rezultat

        def partial_sort(lista, k):
            # You know what, it think I should add one more sorting algorithm Radix Sort!
            n = len(lista)
            for i in range(0, k):
                min_idx = i
                for j in range(i + 1, n):
                    if lista[j] < lista[min_idx]:
                        min_idx = j
                temp = lista[i]
                lista[i] = lista[min_idx]
                lista[min_idx] = temp
            
            return substr_list(lista, 0, k)

        def extinde(l1, l2): 
            #umm. merges two lists
            for el in l2:
                l1.append(el)

        when started:
            # Every Engine Framework Root. DO NOT DELETE! OR ELSE THE LIBRARY WILL BE DELETED! Made for Python... From Chimp.Bin 2026-2169
            initialize()
            testingsubject = [ 1, 2, 3, "Donut", "Banana", "Vector", 7, 876 ]
            tester2 = "sugus bro"
            testingsubject.append("oi")
            showVariable(ref tester2)
            say(encrypt("ABC", 1045908))
