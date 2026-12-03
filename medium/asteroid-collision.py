class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        # asteroids move the same speed. so positives can only cancel negatives
        # store positive asteroids in a stack, negatives will try to break the top of the stack
        # if there are no positive asteroids, then a negative asteroid escapes and is appended to the output.

        moving_right = []

        for asteroid in asteroids:
            if asteroid > 0:
                moving_right.append(asteroid)
            else:
                equality = False
                while moving_right and asteroid*-1 >= moving_right[-1]:
                    if moving_right[-1] < 0:
                        break
                    rightmost = moving_right.pop()
                    if asteroid*-1 == rightmost:
                        equality = True
                        break

                # check if cleared all
                if (not moving_right or moving_right[-1] < 0) and not equality:
                    moving_right.append(asteroid)
        
        return moving_right