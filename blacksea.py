from random import randint

def dice():
    dice_result = randint(1,10)
    #print(dice_result)
    return dice_result

def multi_throw(x):
    throw_result = 0
    for i in range(x):
        throw_result += dice()
    return throw_result

def to_hit(target, thr):
    hit_counter = 0
    crits = 0
    
    for x in range(thr):
        check = dice()
        if check <= target:
            hit_counter += 1
            #print('hit')
        if check == 1:
            crits += 1
            #print('crit')
    return hit_counter, crits


def broadside(heavy, light, carronades, target):
    damage = 0
    crits = 0
    for x in range(heavy):
        check = dice()
        if check <= target:
            damage += 2
            print('heavy hit')
        if check == 1:
            crits += 1
            print('crit')
            
    for x in range(light):
        check = dice()
        if check <= target:
            damage += 1
            print('light hit')
        if check == 1:
            crits += 1
            print('crit')
            
    for x in range(carronades):
        check = dice()
        if check <= target:
            damage += 3
            print('carronade hit')
        if check == 1:
            crits += 1
            print('crit')
    
    return damage
shots = 100
dmg = 0
target = 4
for x in range(shots):
    brds = broadside(4,0,0,target)
    dmg = dmg + brds
    print(f'Total damage: ', brds)
print(dmg/shots)



    
        




