import os
import shutil
import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox


class FileOrganizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("File Organizer")
        self.root.geometry("600x500")
        self.selected_directory = None

        self.extensions = {
            ".jpg": "Images",
            ".png": "Images",
            ".gif": "Images",
            ".mp4": "Videos",
            ".mov": "Videos",
            ".doc": "Documents",
            ".pdf": "Documents",
            ".txt": "Documents",
            ".mp3": "Music",
            ".wav": "Music",
        }

        # Create UI elements
        self.create_widgets()

    def create_widgets(self):
        # Title label
        title_label = tk.Label(
            self.root, text="File Organizer", font=("Arial", 16, "bold")
        )
        title_label.pack(pady=10)

        # Directory selection frame
        dir_frame = tk.Frame(self.root)
        dir_frame.pack(pady=10, padx=10, fill=tk.X)

        tk.Label(dir_frame, text="Selected folder:", font=("Arial", 10)).pack(
            side=tk.LEFT
        )
        self.dir_label = tk.Label(dir_frame, text="None", font=("Arial", 10), fg="blue")
        self.dir_label.pack(side=tk.LEFT, padx=5)

        # Browse button
        browse_btn = tk.Button(
            self.root,
            text="Browse Folder",
            command=self.browse_folder,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10),
        )
        browse_btn.pack(pady=5)

        # Log area
        log_label = tk.Label(
            self.root, text="Organization Log:", font=("Arial", 10, "bold")
        )
        log_label.pack(pady=(10, 0), padx=10, anchor=tk.W)

        self.log_text = scrolledtext.ScrolledText(
            self.root, height=15, width=70, font=("Courier", 9)
        )
        self.log_text.pack(pady=5, padx=10, fill=tk.BOTH, expand=True)

        # Organize button
        organize_btn = tk.Button(
            self.root,
            text="Start Organization",
            command=self.organize_files,
            bg="#2196F3",
            fg="white",
            font=("Arial", 10),
        )
        organize_btn.pack(pady=10)

    def browse_folder(self):
        folder = filedialog.askdirectory(title="Select a folder to organize")
        if folder:
            self.selected_directory = folder
            self.dir_label.config(text=folder)
            self.log_text.insert(tk.END, f"Selected folder: {folder}\n")
            self.log_text.see(tk.END)

    def organize_files(self):
        if not self.selected_directory:
            messagebox.showwarning("Warning", "Please select a folder first!")
            return

        self.log_text.insert(tk.END, "\n--- Starting organization ---\n")
        self.log_text.see(tk.END)
        self.root.update()

        try:
            for filename in os.listdir(self.selected_directory):
                file_path = os.path.join(self.selected_directory, filename)

                if os.path.isfile(file_path):
                    extension = os.path.splitext(filename)[1].lower()

                    if extension in self.extensions:
                        folder_name = self.extensions[extension]
                        folder_path = os.path.join(self.selected_directory, folder_name)
                        os.makedirs(folder_path, exist_ok=True)

                        destination_path = os.path.join(folder_path, filename)
                        shutil.move(file_path, destination_path)

                        message = f"✓ Moved {filename} to {folder_name} folder.\n"
                        self.log_text.insert(tk.END, message)
                    else:
                        message = f"✗ Skipped {filename}. Unknown file extension.\n"
                        self.log_text.insert(tk.END, message)
                else:
                    message = f"✗ Skipped {filename}. It is a directory.\n"
                    self.log_text.insert(tk.END, message)

                self.log_text.see(tk.END)
                self.root.update()

            self.log_text.insert(tk.END, "\n--- File organization completed ---\n")
            self.log_text.see(tk.END)
            messagebox.showinfo("Success", "File organization completed!")

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
            self.log_text.insert(tk.END, f"\nError: {str(e)}\n")
            self.log_text.see(tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = FileOrganizerApp(root)
    root.mainloop()
