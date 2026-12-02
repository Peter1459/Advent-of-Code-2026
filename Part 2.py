#r,v,b,g,y,o
#array = list('ryyrvrbobvovorobrvvobbororboyvvrbobroboborovboryroyorrooorbborboboyooovrrorovrvbrrryooooorrbrorrrybyrrvyrbborooroooryboyvvybybrbrovyrrrobbrbyybrrvrrryovrovyyvyrrborobrvrobryyrborvovrrrroorrrvryryrryyovbvyboybvoorrbybbrvrbvooyoybborbybvboooorvoyrybrbbrrbbryobrrbrrbrrrooyrrrovvrbrrrbrobrobboyrrrbrororbvrrybvoyovyvbbbrooyvbrrooboobrbrbrborrrryrvborboororryvbrrbrrrbbyobbrryoovbbbyoobbryboobrrrborbbrorvyybvborvoorobrbyrrvbyorybbvbyobboryoorrbvorvbbbyvoryorybrbroobrorryyyroorbovbybrrbrrobbbbvorovryrovbrrrrybrorbryboorvboyrvoorrrbrbvovbbvrvrororobbbrrvroooyobvooyvrbrroyrrroryvrbboyrrvorooorybbyvorrorobbrorbborrbbbbvovryvbvbvvooybbboyyrbrvyvrroobobroyoorroyroovoobborrobyroobrboroooovoobbbvrorrrovrbrybbvbyobyrbbybrbyoroyobbbrvrvyrrobyoobrorvyoroborrorroryoyboyvooobbobyvvbyrbrrbbbrroroyrorbvororrooybobroobrrbbrrorbrboobrbobbrboyvvboooryrorvrvrbrbovrrrrbvrorrooroobyoobbyboryrvryrbbrorybyoooorbrrbobbyooryborybvbybrovobroyyovvvrvoyrovryvroybrvvyroyboooybooyorrorbrobobvoyoobyryyryvoobovbyybovybovoryrorrvrorrybyybrrboo')
array = list('groovyyoyo')

length=(len(array))
red = -1
orange = -1
yellow = -1
green = -1
blue = -1
violet = -1

for colour in range(length):
 match array[colour]:
    case 'r':
        red += 1
    case 'o':
        orange += 1
    case 'y':
        yellow += 1
    case 'g':
        green += 1
    case 'b':
        blue += 1
    case 'v':
        violet += 1

count = 1
if red != -1:
    count += red
if orange != -1:
    count += orange
if yellow != -1:
    count += yellow
if green != -1:
    count += green
if blue != -1:
    count += blue
if violet != -1:
    count += violet

change = 0
if red != -1:
    if violet != -1:
        change += 5
        if blue != -1:
            change += 5
            if green != -1:
                change += 5
            elif yellow != -1:
                change += 4
                if orange != -1:
                    change += 5
#the block above to find change works for my input only

total = count*6 + change
print(count, "count")
print(change, "change")
print(total, "total")

print(red)
print(orange)
print(yellow)
print(green)
print(blue)
print(violet)

