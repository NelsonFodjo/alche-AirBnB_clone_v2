#!/usr/bin/python3
"""Defines the HBNBCommand command interpreter for AirBnB clone."""
import ast
import cmd
import re
import shlex
from models import storage
from models.base_model import BaseModel
from models.user import User
from models.state import State
from models.city import City
from models.amenity import Amenity
from models.place import Place
from models.review import Review


class HBNBCommand(cmd.Cmd):
    """Command interpreter supporting parameterized create and storage."""

    prompt = "(hbnb) "
    CLASSES = {
        "BaseModel": BaseModel,
        "User": User,
        "State": State,
        "City": City,
        "Amenity": Amenity,
        "Place": Place,
        "Review": Review,
    }

    def emptyline(self):
        """Do nothing when an empty line is entered."""
        pass

    def do_quit(self, arg):
        """Quit command to exit the program."""
        return True

    def do_EOF(self, arg):
        """EOF command to exit the program."""
        print()
        return True

    @staticmethod
    def _parse_param_value(raw_val):
        """Parse a <value> token into str, float, or int."""
        if (
            len(raw_val) >= 2
            and raw_val.startswith('"')
            and raw_val.endswith('"')
        ):
            inner = raw_val[1:-1]
            # Validate unescaped double quotes inside string
            i = 0
            unescaped = []
            while i < len(inner):
                ch = inner[i]
                if ch == "\\":
                    if i + 1 < len(inner):
                        nxt = inner[i + 1]
                        if nxt == '"':
                            unescaped.append('"')
                        elif nxt == "_":
                            unescaped.append("_")
                        elif nxt == "\\":
                            unescaped.append("\\")
                        else:
                            unescaped.append("\\" + nxt)
                        i += 2
                    else:
                        return None
                elif ch == '"':
                    return None
                elif ch == "_":
                    unescaped.append(" ")
                    i += 1
                else:
                    unescaped.append(ch)
                    i += 1
            return "".join(unescaped)

        if re.fullmatch(r"-?\d+\.\d+", raw_val):
            try:
                return float(raw_val)
            except ValueError:
                return None

        if re.fullmatch(r"-?\d+", raw_val):
            try:
                return int(raw_val)
            except ValueError:
                return None

        return None

    def _apply_update(self, obj, attr_name, raw_val):
        """Cast and set a single attribute on an instance."""
        if attr_name in ("id", "created_at", "updated_at"):
            return

        if hasattr(obj, attr_name):
            attr_type = type(getattr(obj, attr_name))
            if attr_type is not str and not isinstance(raw_val, (int, float)):
                try:
                    raw_val = attr_type(raw_val)
                except (ValueError, TypeError):
                    pass
        elif not isinstance(raw_val, (int, float)):
            try:
                raw_val = int(raw_val)
            except ValueError:
                try:
                    raw_val = float(raw_val)
                except ValueError:
                    pass

        setattr(obj, attr_name, raw_val)

    def do_create(self, arg):
        """Create a new instance with optional <key>=<value> parameters."""
        tokens = shlex.split(arg, posix=False)
        if not tokens:
            print("** class name missing **")
            return
        cls_name = tokens[0]
        if cls_name not in self.CLASSES:
            print("** class doesn't exist **")
            return

        kwargs = {}
        for param in tokens[1:]:
            if "=" not in param:
                continue
            key, raw_val = param.split("=", 1)
            if not re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", key):
                continue
            parsed = self._parse_param_value(raw_val)
            if parsed is not None:
                kwargs[key] = parsed

        instance = self.CLASSES[cls_name](**kwargs)
        instance.save()
        print(instance.id)

    def do_show(self, arg):
        """Print the string representation of an instance by class and id."""
        args = shlex.split(arg)
        if not args:
            print("** class name missing **")
            return
        cls_name = args[0]
        if cls_name not in self.CLASSES:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(cls_name, args[1])
        obj = storage.all().get(key)
        if obj is None:
            print("** no instance found **")
            return
        print(obj)

    def do_destroy(self, arg):
        """Delete an instance by class and id and save changes."""
        args = shlex.split(arg)
        if not args:
            print("** class name missing **")
            return
        cls_name = args[0]
        if cls_name not in self.CLASSES:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(cls_name, args[1])
        objects = storage.all()
        if key not in objects:
            print("** no instance found **")
            return
        storage.delete(objects[key])
        storage.save()

    def do_all(self, arg):
        """Print string representations of all instances or by class."""
        args = shlex.split(arg)
        if not args:
            objects = storage.all()
            print([str(obj) for obj in objects.values()])
            return
        cls_name = args[0]
        if cls_name not in self.CLASSES:
            print("** class doesn't exist **")
            return
        objects = storage.all(self.CLASSES[cls_name])
        print([str(obj) for obj in objects.values()])

    def do_count(self, arg):
        """Count the number of instances of a given class."""
        args = shlex.split(arg)
        if not args:
            print("** class name missing **")
            return
        cls_name = args[0]
        if cls_name not in self.CLASSES:
            print("** class doesn't exist **")
            return
        objects = storage.all(self.CLASSES[cls_name])
        print(len(objects))

    def do_update(self, arg):
        """Update an instance attribute by class name, id, attr, and value."""
        args = shlex.split(arg)
        if not args:
            print("** class name missing **")
            return
        cls_name = args[0]
        if cls_name not in self.CLASSES:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(cls_name, args[1])
        obj = storage.all().get(key)
        if obj is None:
            print("** no instance found **")
            return
        if len(args) < 3:
            print("** attribute name missing **")
            return
        if len(args) < 4:
            print("** value missing **")
            return

        self._apply_update(obj, args[2], args[3])
        obj.save()

    def default(self, line):
        """Parse <class name>.<method>(<args>) syntax."""
        match = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\.([a-z_]+)\((.*)\)$",
                         line.strip())
        if not match:
            super().default(line)
            return

        cls_name, method, raw_args = match.groups()
        if method == "all":
            self.do_all(cls_name)
        elif method == "count":
            self.do_count(cls_name)
        elif method == "show":
            obj_id = raw_args.strip().strip('"').strip("'")
            self.do_show("{} {}".format(cls_name, obj_id))
        elif method == "destroy":
            obj_id = raw_args.strip().strip('"').strip("'")
            self.do_destroy("{} {}".format(cls_name, obj_id))
        elif method == "update":
            self._handle_dot_update(cls_name, raw_args)
        else:
            super().default(line)

    def _handle_dot_update(self, cls_name, raw_args):
        """Handle <Class>.update(<id>, ...) calls including dict syntax."""
        dict_match = re.match(
            r'^["\']?([^,"\']+)["\']?\s*,\s*(\{.*\})\s*$',
            raw_args.strip()
        )
        if dict_match:
            obj_id, dict_str = dict_match.groups()
            if cls_name not in self.CLASSES:
                print("** class doesn't exist **")
                return
            key = "{}.{}".format(cls_name, obj_id.strip())
            obj = storage.all().get(key)
            if obj is None:
                print("** no instance found **")
                return
            try:
                updates = ast.literal_eval(dict_str)
            except (ValueError, SyntaxError):
                return
            if isinstance(updates, dict):
                for attr_name, val in updates.items():
                    self._apply_update(obj, str(attr_name), val)
                obj.save()
            return

        parts = [p.strip() for p in raw_args.split(",")]
        if not parts or parts[0] == "":
            self.do_update(cls_name)
            return
        obj_id = parts[0].strip('"').strip("'")
        if len(parts) < 2 or parts[1] == "":
            self.do_update("{} {}".format(cls_name, obj_id))
            return
        attr_name = parts[1].strip('"').strip("'")
        if len(parts) < 3 or parts[2] == "":
            self.do_update("{} {} {}".format(cls_name, obj_id, attr_name))
            return
        attr_val = parts[2].strip('"').strip("'")
        self.do_update(
            '{} {} {} "{}"'.format(cls_name, obj_id, attr_name, attr_val)
        )


if __name__ == "__main__":
    HBNBCommand().cmdloop()
