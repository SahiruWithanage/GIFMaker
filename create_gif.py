# A simple program to make GIFs
import imageio.v3 as iio

# Make lists to keep the image names and the actual data
filenames_list = []
image_data = []

# Take file locations as inputs from the user
choice = 'Y'
while choice == 'Y':
    print(' ')
    filename = input('Enter the filename: ')
    filenames_list.append(filename)

    valid_input = False
    while not valid_input:
        choice = input('Do you want to add more? (Y/N): ').upper()
        if choice == 'Y' or choice == 'N':
            valid_input = True
        else:
            print('Invalid option! Try again.')
            print(' ')

# Read image data for each item in the list
for files in filenames_list:
    image_data.append(iio.imread(files))

# Make the GIF
iio.imwrite('neko_punch.gif', image_data, duration=500, loop=0)
print('GIF Created!!!')
