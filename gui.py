from Wezel import *
import tkinter as tk


if __name__ == '__main__':

    # --------------------
    # region DANE
    # --------------------

    structures = {
        "Singly Linked List": SinglyLinkedList(),
        "Doubly Linked List": DoublyLinkedList(),
        "Circular SLL": CircularSinglyLinkedList(),
        "Circular DLL": CircularDoublyLinkedList(),
        "Queue FIFO": QueueFIFO(),
        "Stack LIFO": StackLIFO()
    }

    # endregion
    # --------------------
    # region FUNKCJE
    # --------------------

    def refresh_view():
        current = structures[structure_var.get()]

        if hasattr(current, "to_list"):
            state_label.config(
                text=str(current.to_list())
            )

        draw_structure()

    def add_beginning():
        try:
            value = int(entry.get())
        except ValueError:
            error_label.config(
                text="To nie jest liczba całkowita!"
            )
            entry.delete(0, tk.END)
            return

        current = structures[structure_var.get()]

        if hasattr(current, "add_at_beginning"):
            current.add_at_beginning(value)

        entry.delete(0, tk.END)
        error_label.config(text="")

        refresh_view()

    def add_end():
        try:
            value = int(entry.get())
        except ValueError:
            error_label.config(
                text="To nie jest liczba całkowita!"
            )
            entry.delete(0, tk.END)
            return

        current = structures[structure_var.get()]

        if hasattr(current, "add_at_end"):
            current.add_at_end(value)

        entry.delete(0, tk.END)
        error_label.config(text="")

        refresh_view()

    def remove_beginning():
        current = structures[structure_var.get()]

        result = None

        if hasattr(current, "remove_from_beginning"):
            result = current.remove_from_beginning()

        result_label.config(
            text=f"Wynik operacji: {result}"
        )

        error_label.config(text="")
        refresh_view()

    def remove_end():
        current = structures[structure_var.get()]

        result = None

        if hasattr(current, "remove_from_end"):
            result = current.remove_from_end()

        result_label.config(
            text=f"Wynik operacji: {result}"
        )

        error_label.config(text="")
        refresh_view()

    def remove_value():
        try:
            value = int(entry.get())
        except ValueError:
            error_label.config(
                text="To nie jest liczba całkowita!"
            )
            entry.delete(0, tk.END)
            return

        current = structures[structure_var.get()]

        result = None

        if hasattr(current, "remove_value"):
            result = current.remove_value(value)

        result_label.config(
            text=f"Wynik operacji: {result}"
        )

        error_label.config(text="")
        entry.delete(0, tk.END)

        refresh_view()

    def find():
        try:
            value = int(entry.get())
        except ValueError:
            error_label.config(
                text="To nie jest liczba całkowita!"
            )
            entry.delete(0, tk.END)
            return

        current = structures[structure_var.get()]

        result = None

        if hasattr(current, "find"):
            node = current.find(value)

            if node is not None:
                result = node.value

        result_label.config(
            text=f"Wynik operacji: {result}"
        )

        entry.delete(0, tk.END)
        error_label.config(text="")


    def draw_structure():
        canvas.delete("all")

        current = structures[structure_var.get()]
        structure = structure_var.get()

        if not hasattr(current, "to_list"):
            return

        values = current.to_list()

        for i, value in enumerate(values):

            x = 50 + i * 120
            y = 100

            canvas.create_rectangle(
                x, y,
                x + 60, y + 40
            )

            canvas.create_text(
                x + 30,
                y + 20,
                text=str(value)
            )

            if i < len(values) - 1:

                canvas.create_line(
                    x + 60,
                    y + 20,
                    x + 120,
                    y + 20,
                    arrow=tk.LAST
                )

                if structure in (
                        "Doubly Linked List",
                        "Circular DLL"
                ):
                    canvas.create_line(
                        x + 120,
                        y + 30,
                        x + 60,
                        y + 30,
                        arrow=tk.LAST
                    )
        if structure in (
                "Circular SLL",
                "Circular DLL"
        ) and len(values) > 0:
            first_x = 50
            first_y = 100
            last_x = 50 + (len(values) - 1) * 120
            last_y = 100

            canvas.create_line(
                last_x + 60,  # prawa krawędź tail
                last_y + 20,
                last_x + 90,
                last_y + 20
            )

            canvas.create_line(
                last_x + 90,
                last_y + 20,
                last_x + 90,
                last_y + 80
            )

            canvas.create_line(
                last_x + 90,
                last_y + 80,
                first_x + 30,
                last_y + 80
            )

            canvas.create_line(
                first_x + 30,
                last_y + 80,
                first_x + 30,
                first_y + 40,
                arrow=tk.LAST
            )

        if structure == "Circular DLL" and len(values) > 0:
            first_x = 50
            first_y = 100

            last_x = 50 + (len(values) - 1) * 120
            last_y = 100

            canvas.create_line(
                first_x,  # lewa krawędź head
                first_y + 20,
                first_x - 30,
                first_y + 20
            )

            canvas.create_line(
                first_x - 30,
                first_y + 20,
                first_x - 30,
                first_y - 40
            )

            canvas.create_line(
                first_x - 30,
                first_y - 40,
                last_x + 30,
                first_y - 40
            )

            canvas.create_line(
                last_x + 30,
                first_y - 40,
                last_x + 30,
                first_y,
                arrow=tk.LAST
            )


    # endregion
    # --------------------
    # region OKNO
    # --------------------

    app_window = tk.Tk()
    app_window.title("Struktury danych")
    app_window.geometry("800x600")

    app_window.grid_columnconfigure(1, weight=1)
    app_window.grid_rowconfigure(0, weight=1)

    # endregion
    # --------------------
    # region KONTENERY
    # --------------------

    control_frame = tk.Frame(
        app_window,
        padx=10,
        pady=10
    )

    control_frame.grid(
        row=0,
        column=0,
        sticky="ns"
    )

    canvas_frame = tk.Frame(
        app_window,
        padx=10,
        pady=10
    )

    canvas_frame.grid(
        row=0,
        column=1,
        sticky="nsew"
    )

    # endregion
    # --------------------
    # region WIDGETY
    # --------------------

    structure_label = tk.Label(
        control_frame,
        text="Wybierz strukturę:"
    )

    result_label = tk.Label(
        control_frame,
        text="Wynik operacji: "
    )

    structure_var = tk.StringVar()

    structure_dropdown = tk.OptionMenu(
        control_frame,
        structure_var,
        "Singly Linked List",
        "Doubly Linked List",
        "Circular SLL",
        "Circular DLL",
        "Queue FIFO",
        "Stack LIFO"
    )

    structure_var.set("Singly Linked List")

    entry = tk.Entry(control_frame)

    state_label = tk.Label(
        control_frame,
        text="Struktura jest pusta"
    )

    error_label = tk.Label(
        control_frame,
        text="",
        fg="red"
    )

    add_beginning_button = tk.Button(
        control_frame,
        text="Dodaj na początek",
        command=add_beginning
    )

    add_end_button = tk.Button(
        control_frame,
        text="Dodaj na koniec",
        command=add_end
    )

    remove_beginning_button = tk.Button(
        control_frame,
        text="Usuń z początku",
        command=remove_beginning
    )

    remove_end_button = tk.Button(
        control_frame,
        text="Usuń z końca",
        command=remove_end
    )

    remove_value_button = tk.Button(
        control_frame,
        text="Usuń wartość",
        command=remove_value
    )

    find_button = tk.Button(
        control_frame,
        text="Znajdź wartość",
        command=find
    )

    canvas = tk.Canvas(
        canvas_frame,
        bg="white"
    )

    canvas.pack(
        fill="both",
        expand=True
    )

    canvas.create_rectangle(
        100, 100,
        160, 140
    )

    canvas.create_text(
        130, 120,
        text="4"
    )

    canvas.create_rectangle(
        250, 100,
        310, 140
    )

    canvas.create_text(
        280, 120,
        text="9"
    )

    canvas.create_line(
        160, 120,
        250, 120,
        arrow=tk.LAST
    )

    # endregion
    # --------------------
    # region UKŁAD
    # --------------------

    structure_label.grid(row=0, column=0, sticky="w")
    structure_dropdown.grid(row=1, column=0, sticky="ew")

    entry.grid(row=2, column=0, sticky="ew", pady=5)

    state_label.grid(row=3, column=0, sticky="w", pady=5)

    add_beginning_button.grid(row=4, column=0, sticky="ew")
    add_end_button.grid(row=5, column=0, sticky="ew")

    remove_beginning_button.grid(row=6, column=0, sticky="ew")
    remove_end_button.grid(row=7, column=0, sticky="ew")

    remove_value_button.grid(row=8, column=0, sticky="ew")
    find_button.grid(row=9, column=0, sticky="ew")

    result_label.grid(row=10, column=0, sticky="w", pady=10)

    error_label.grid(row=11, column=0, sticky="w")

    # endregion

    refresh_view()

    app_window.mainloop()