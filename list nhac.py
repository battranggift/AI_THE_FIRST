import webbrowser

class Playlist:
	def __init__(self,singer_name,album_name,vids):
		self.singer_name = singer_name
		self.album_name = album_name
		self.vids = vids

class Video:
	def __init__(self,vid_name,vid_link):
		self.vid_name = vid_name
		self.vid_link = vid_link
	def open(self):
		webbrowser.open(self.vid_link)			

def input_video():
	vid_name = input("Nhập tên video nhạc: ").title()
	vid_link = input("Nhập đường dẫn video nhạc: ")
	vid = Video(vid_name,vid_link)
	return vid

def print_vid(vid):
	print("-----------")	
	print("Video:",vid.vid_name)
	print("Link nhạc:",vid.vid_link)

def input_videos():
	vids = []
	total = int(input("Số video trong playlist nhạc: "))
	for i in range(total):
		print("*********")
		print("Nhập vào thông tin video thứ",i+1)
		vid = input_video()
		vids.append(vid)
	return vids	

def print_vids(vids):
	for i in range(len(vids)):
		print_vid(vids[i])

def write_videos_to_txt(vids,file):
	total = len(vids)
	# with open("listnhac.txt","w") as file:
	file.write(str(total) + "\n")
	for i in range(int(total)):
		file.write(vids[i].vid_name + "\n")
		file.write(vids[i].vid_link + "\n")

def read_videos_from_txt(file):
	vids = []
	# with open("listnhac.txt","r") as file:
	total = file.readline()
	for i in range(int(total)):
		vid_name = file.readline().rstrip()
		vid_link = file.readline().rstrip()
		vid = Video(vid_name,vid_link)
		vids.append(vid)
	return vids		

def input_playlist():
	singer_name = input("Nhập tên ca sĩ: ").title()
	album_name = input("Nhập tên album nhạc: ").title()
	vids = input_videos()
	playlist = Playlist(singer_name,album_name,vids)
	return playlist

def print_playlist(playlist):
	print("-------------")	
	print("Ca sĩ:",playlist.singer_name)
	print("Album:",playlist.album_name)
	print_vids(playlist.vids)

def write_playlist_to_txt(playlist):
	with open("listnhac.txt","w") as file:
		file.write(playlist.singer_name + "\n")
		file.write(playlist.album_name + "\n")
		write_videos_to_txt(playlist.vids,file)
	print("Save data successfully!")	

def read_playlist_from_txt():
	with open("listnhac.txt","r") as file:
		singer_name = file.readline().rstrip()
		album_name = file.readline().rstrip()
		vids = read_videos_from_txt(file)
	playlist = Playlist(singer_name,album_name,vids)
	return playlist	


def select_in_range(promt,min,max):
	choice = input(promt)
	while not choice.isdigit() or int(choice) < min or int(choice) > max:
		choice = input(promt)
	choice = int(choice)
	return choice

def show_infor_playlist(playlist):
	print("-------")	
	print("Thông tin list nhạc:")
	print("Tên ca sĩ:",playlist.singer_name)
	print("Album:",playlist.album_name)
	print("-------")	
	print("Danh sách video trong list nhạc:")
	for i in range(len(playlist.vids)):
		print(i+1,". ",end="")
		print(playlist.vids[i].vid_name)

def play_video(playlist):
	print("-------")	
	print("Danh sách video trong list nhạc:")
	for i in range(len(playlist.vids)):
		print(i+1,". ",end="")
		print(playlist.vids[i].vid_name)
	choice = select_in_range("Chọn video để phát: ",1,len(playlist.vids))	
	playlist.vids[choice-1].open()

def add_video(playlist):
	new_vid = input_video()
	playlist.vids.append(new_vid)
	return playlist

def remove_video(playlist):
	print("-------")	
	print("Danh sách video trong list nhạc:")
	for i in range(len(playlist.vids)):
		print(i+1,". ",end="")
		print(playlist.vids[i].vid_name)
	choice = select_in_range("Chọn video để xóa: ",1,len(playlist.vids))		
	new_playlist = []
	for i in range(len(playlist.vids)):
		if i == choice-1:
			continue
		new_playlist.append(playlist.vids[i])
	playlist.vids = new_playlist	
	return playlist

def edit_playlist(playlist):
	print("----------")	
	print("Người dùng được quyền chỉnh xửa các mục sau: ")
	print("1. Xửa tên ca sĩ.")
	print("2. Xửa tên Album.")
	choice = select_in_range("Chọn mục để chỉnh xửa: ",1,2)
	if choice == 1:
		new_singer = input("Nhập tên ca sĩ mới: ").title()		
		playlist.singer_name = new_singer
	if choice == 2:
		new_album = input("Nhập tên album mới: ").title()
		playlist.album_name = new_album
	return playlist		

def show_menu():
	print("--------")
	print("Main Menu:")
	print("--------------------------------------------")
	print("|Option 1: Create a playlist.              |")
	print("|Option 2: Show information about playlist.|")
	print("|Option 3: Select a video to play.         |")
	print("|Option 4: Add a video to playlist.        |")
	print("|Option 5: Remove a video from playlist.   |")
	print("|Option 6: Edit information of playlist.   |")
	print("|Option 7: Save and Exit.                  |")
	print("--------------------------------------------")

def main():
	try:
		playlist = read_playlist_from_txt()
		print("Load data successfully!")
	except:
		print("Chưa có dữ liệu trên hệ thống!!!\nBạn hãy khởi tạo.")

	while True:
		show_menu()
		choice = select_in_range("Enter your selection: ",1,7)
		if choice == 1:
			playlist = input_playlist()
			input("\nEnter anykey to continue......\n")
		elif choice == 2:
			show_infor_playlist(playlist)
			input("\nEnter anykey to continue......\n")
		elif choice == 3:
			play_video(playlist)
			input("\nEnter anykey to continue......\n")	
		elif choice == 4:
			playlist = add_video(playlist)
			input("\nEnter anykey to continue......\n")	
		elif choice == 5:
			playlist = remove_video(playlist)
			input("\nEnter anykey to continue......\n")	
		elif choice == 6:
			playlist = edit_playlist(playlist)
			input("\nEnter anykey to continue......\n")				
		else:
			write_playlist_to_txt(playlist)	
			break

main()
