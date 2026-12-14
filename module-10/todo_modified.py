# Name: Jonathan Guadron
# Date: December 13, 2026
# Course: CSD-325 Advanced Python
# Assignment: Module 10.2 - GUI toDO
# Purpose: Create a modified scrolling To-Do application using Tkinter.
# Source: Tkinter By Example - Listing 2.2
# https://github.com/Dvlv/Tkinter-By-Example/blob/master/Code/Chapter2-2.py

import tkinter as tk
import tkinter.messagebox as msg


class Todo(tk.Tk):
    def __init__(self, tasks=None):
        super().__init__()

        if not tasks:
            self.tasks = []
        else:
            self.tasks = tasks

        # Set the application title and window size.
        self.title("Guadron-ToDo")
        self.geometry("420x400")

        # Create the File menu with an Exit option.
        self.menu_bar = tk.Menu(self)
        self.config(menu=self.menu_bar)

        self.file_menu = tk.Menu(
            self.menu_bar,
            tearoff=0,
            bg="#164D82",
            fg="white",
            activebackground="#FFB45C",
            activeforeground="black"
        )

        self.menu_bar.add_cascade(
            label="File",
            menu=self.file_menu
        )

        self.file_menu.add_command(
            label="Exit",
            command=self.destroy
        )

        # Define complementary colors for the task list.
        self.colour_schemes = [
            {"bg": "#FFB45C", "fg": "black"},
            {"bg": "#164D82", "fg": "white"}
        ]

        # Display instructions for adding and deleting tasks.
        self.instructions = tk.Label(
            self,
            text="Press Enter to Add a Task - Right Click to Delete",
            bg="#164D82",
            fg="white",
            pady=10
        )

        self.instructions.pack(side=tk.TOP, fill=tk.X)

        # Create the canvas and frames for the scrolling task list.
        self.tasks_canvas = tk.Canvas(self)

        self.tasks_frame = tk.Frame(self.tasks_canvas)
        self.text_frame = tk.Frame(self)

        self.scrollbar = tk.Scrollbar(
            self,
            orient="vertical",
            command=self.tasks_canvas.yview
        )

        self.tasks_canvas.configure(
            yscrollcommand=self.scrollbar.set
        )

        # Create the text box for entering new tasks.
        self.task_create = tk.Text(
            self.text_frame,
            height=3,
            bg="white",
            fg="black"
        )

        self.task_create.pack(side=tk.BOTTOM, fill=tk.X)
        self.text_frame.pack(side=tk.BOTTOM, fill=tk.X)

        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tasks_canvas.pack(
            side=tk.TOP,
            fill=tk.BOTH,
            expand=1
        )

        self.canvas_frame = self.tasks_canvas.create_window(
            (0, 0),
            window=self.tasks_frame,
            anchor="nw"
        )

        self.task_create.focus_set()

        # Identify macOS for right-click compatibility.
        self.on_mac = self.tk.call(
            "tk", "windowingsystem"
        ) == "aqua"

        for task in self.tasks:
            task.pack(side=tk.TOP, fill=tk.X)
            self.bind_delete(task)

        # Configure keyboard and scrolling events.
        self.task_create.bind("<Return>", self.add_task)

        self.tasks_frame.bind(
            "<Configure>", self.on_frame_configure
        )

        self.bind_all("<MouseWheel>", self.mouse_scroll)
        self.bind_all("<Button-4>", self.mouse_scroll)
        self.bind_all("<Button-5>", self.mouse_scroll)

        self.tasks_canvas.bind(
            "<Configure>", self.task_width
        )

    def bind_delete(self, task):
        """Bind the right mouse button to delete a task."""

        if self.on_mac:
            task.bind("<Button-2>", self.remove_task)
            task.bind("<Control-Button-1>", self.remove_task)
        else:
            task.bind("<Button-3>", self.remove_task)

    def add_task(self, event=None):
        """Add a new task when the user presses Enter."""

        task_text = self.task_create.get(
            "1.0", tk.END
        ).strip()

        if len(task_text) > 0:
            new_task = tk.Label(
                self.tasks_frame,
                text=task_text,
                pady=10,
                wraplength=380
            )

            self.set_task_colour(len(self.tasks), new_task)

            # Allow the user to right-click to delete a task.
            self.bind_delete(new_task)

            new_task.pack(side=tk.TOP, fill=tk.X)

            self.tasks.append(new_task)

        self.task_create.delete("1.0", tk.END)

        return "break"

    def remove_task(self, event):
        """Ask for confirmation before deleting a task."""

        task = event.widget

        if msg.askyesno(
            "Really Delete?",
            "Delete " + task.cget("text") + "?"
        ):
            self.tasks.remove(task)
            task.destroy()
            self.recolour_tasks()

    def recolour_tasks(self):
        """Update the alternating colors after deleting a task."""

        for index, task in enumerate(self.tasks):
            self.set_task_colour(index, task)

    def set_task_colour(self, position, task):
        """Assign alternating colors to each task."""

        _, task_style_choice = divmod(position, 2)

        my_scheme_choice = self.colour_schemes[
            task_style_choice
        ]

        task.configure(bg=my_scheme_choice["bg"])
        task.configure(fg=my_scheme_choice["fg"])

    def on_frame_configure(self, event=None):
        """Update the scrolling area when tasks change."""

        self.tasks_canvas.configure(
            scrollregion=self.tasks_canvas.bbox("all")
        )

    def task_width(self, event):
        """Adjust the task list width to match the window."""

        canvas_width = event.width

        self.tasks_canvas.itemconfig(
            self.canvas_frame,
            width=canvas_width
        )

    def mouse_scroll(self, event):
        """Allow the user to scroll through the task list."""

        if event.delta:
            if self.on_mac:
                move = -event.delta
            else:
                move = int(-1 * (event.delta / 120))

            self.tasks_canvas.yview_scroll(move, "units")

        else:
            if event.num == 5:
                move = 1
            else:
                move = -1

            self.tasks_canvas.yview_scroll(move, "units")


# Start the To-Do application.
if __name__ == "__main__":
    todo = Todo()
    todo.mainloop()