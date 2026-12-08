from dialogs import BaseDialog, ObstacleDialog
from entry_layout import EntryLayout
from list_layout import ListLayout
from footer import Footer
from buttons import Buttons
from graph import Graph
import sympy as sp
import math
from PySide6.QtWidgets import (
    QMainWindow,
    QVBoxLayout,
    QHBoxLayout,
    QWidget
)


class Window(QMainWindow):
    """Main application window"""

    def __init__(self) -> None:
        super().__init__()

        main_layout = QVBoxLayout()

        self.soldiers: ListLayout = ListLayout("soldier", BaseDialog(self), self.update_soldiers)
        self.obstacles: ListLayout = ListLayout("obstacle", ObstacleDialog(self), self.plot_graph)
        self.function_points: list[tuple[float, float]] = []

        lower_layout: QHBoxLayout = QHBoxLayout()
        self.graph: Graph = Graph()

        lower_layout.addWidget(self.graph)
        lower_layout.addLayout(Buttons([lambda: self.set_mode("soldier"), lambda: self.set_mode("obstacle"), lambda: self.set_mode("function")],
                                       ["mode soldier", "mode obstacle", "mode function"]))

        self.entry: EntryLayout = EntryLayout(self.plot_graph, self.update_active, self.clear_points)

        self.graph.clicked_signal.connect(self.add_thing)

        lists_layout: QHBoxLayout = QHBoxLayout()

        lists_layout.addLayout(self.soldiers)
        lists_layout.addLayout(self.obstacles)

        main_layout.addLayout(lists_layout)
        main_layout.addLayout(self.entry)
        main_layout.addLayout(lower_layout)

        self.footer = Footer("soldier")
        main_layout.addWidget(self.footer)

        main_container: QWidget = QWidget()
        main_container.setLayout(main_layout)

        self.setWindowTitle("GraphMaster")
        self.setCentralWidget(main_container)

        self.plot_graph()

    def clear_points(self) -> None:
        self.function_points = []

    def plot_graph(self) -> None:
        """updates the graph"""
        self.graph.plot_graph(
            self.entry.text(),
            self.soldiers.get_list(),
            self.obstacles.get_list(),
            self.soldiers.get_active(),
            self.function_points
        )

    def update_active(self) -> None:
        """updates the active soldier"""
        self.soldiers.update_active()
        self.update_soldiers()

    def update_soldiers(self) -> None:
        """Refresh the generated function when the soldier list changes."""
        if self.function_points:
            self.update_function_from_points()
        else:
            self.plot_graph()

    def add_thing(self, x: float | int, y: float | int) -> None:
        if self.footer.mode == "soldier":
            self.soldiers.add_value((x, y))
        elif self.footer.mode == "obstacle":
            self.footer.x = x
            self.footer.y = y
            self.set_mode("mid adding obstacle")
        elif self.footer.mode == "mid adding obstacle":
            distance = math.sqrt((x - self.footer.x) ** 2 + (y - self.footer.y) ** 2)
            if distance < .1:
                return
            self.obstacles.add_value((self.footer.x, self.footer.y, distance))
            self.set_mode("obstacle")
        elif self.footer.mode == "function":
            point = (float(x), float(y))
            if any(point_x == point[0] for point_x, _ in self.function_points):
                return
            self.function_points.append(point)
            self.update_function_from_points()

    def update_function_from_points(self) -> None:
        """Update the equation to interpolate through the collected points."""
        x = sp.symbols("x")
        points_by_x = {point_x: point_y for point_x, point_y in self.function_points}

        active = self.soldiers.get_active()
        soldiers = self.soldiers.get_list()
        if active is not None and 0 <= active < len(soldiers):
            soldier_x, soldier_y = soldiers[active]
            points_by_x.setdefault(float(soldier_x), float(soldier_y))

        points = [
            (sp.Float(point_x, 10), sp.Float(point_y, 10))
            for point_x, point_y in points_by_x.items()
        ]
        expression = sp.interpolate(points, x).expand()
        self.entry.input.setText(str(expression).replace("**", "^"))

    def set_mode(self, mode: str) -> None:
        self.footer.mode = mode
        self.footer.updateFooter()
