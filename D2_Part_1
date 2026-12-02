array = list('ryyrvrbobvovorobrvvobbororboyvvrbobroboborovboryroyorrooorbborboboyooovrrorovrvbrrryooooorrbrorrrybyrrvyrbborooroooryboyvvybybrbrovyrrrobbrbyybrrvrrryovrovyyvyrrborobrvrobryyrborvovrrrroorrrvryryrryyovbvyboybvoorrbybbrvrbvooyoybborbybvboooorvoyrybrbbrrbbryobrrbrrbrrrooyrrrovvrbrrrbrobrobboyrrrbrororbvrrybvoyovyvbbbrooyvbrrooboobrbrbrborrrryrvborboororryvbrrbrrrbbyobbrryoovbbbyoobbryboobrrrborbbrorvyybvborvoorobrbyrrvbyorybbvbyobboryoorrbvorvbbbyvoryorybrbroobrorryyyroorbovbybrrbrrobbbbvorovryrovbrrrrybrorbryboorvboyrvoorrrbrbvovbbvrvrororobbbrrvroooyobvooyvrbrroyrrroryvrbboyrrvorooorybbyvorrorobbrorbborrbbbbvovryvbvbvvooybbboyyrbrvyvrroobobroyoorroyroovoobborrobyroobrboroooovoobbbvrorrrovrbrybbvbyobyrbbybrbyoroyobbbrvrvyrrobyoobrorvyoroborrorroryoyboyvooobbobyvvbyrbrrbbbrroroyrorbvororrooybobroobrrbbrrorbrboobrbobbrboyvvboooryrorvrvrbrbovrrrrbvrorrooroobyoobbyboryrvryrbbrorybyoooorbrrbobbyooryborybvbybrovobroyyovvvrvoyrovryvroybrvvyroyboooybooyorrorbrobobvoyoobyryyryvoobovbyybovybovoryrorrvrorrybyybrrboo')

length=(len(array))
total = 0
for colour in range(length-1):
    match array[colour]:
        case 'r':
            match array[colour+1]:
                case 'r':
                    total += 6
                case 'o':
                    total += 1
                case 'y':
                    total += 2
                case 'g':
                    total += 3
                case 'b':
                    total += 4
                case 'v':
                    total += 5
        case 'o':
            match array[colour+1]:
                case 'r':
                    total += 5
                case 'o':
                    total += 6
                case 'y':
                    total += 1
                case 'g':
                    total += 2
                case 'b':
                    total += 3
                case 'v':
                    total += 4
        case 'y':
            match array[colour+1]:
                case 'r':
                    total += 4
                case 'o':
                    total += 5
                case 'y':
                    total += 6
                case 'g':
                    total += 1
                case 'b':
                    total += 2
                case 'v':
                    total += 3
        case 'g':
            match array[colour+1]:
                case 'r':
                    total += 3
                case 'o':
                    total += 4
                case 'y':
                    total += 5
                case 'g':
                    total += 6
                case 'b':
                    total += 1
                case 'v':
                    total += 2
        case 'b':
            match array[colour+1]:
                case 'r':
                    total += 2
                case 'o':
                    total += 3
                case 'y':
                    total += 4
                case 'g':
                    total += 5
                case 'b':
                    total += 6
                case 'v':
                    total += 1
        case 'v':
            match array[colour+1]:
                case 'r':
                    total += 1
                case 'o':
                    total += 2
                case 'y':
                    total += 3
                case 'g':
                    total += 4
                case 'b':
                    total += 5
                case 'v':
                    total += 6

print(total)
#remember to manualy account for the first colour (r means + 6; o means + 5; ect)
