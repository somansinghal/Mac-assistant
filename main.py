"""
Mac Assistant - A comprehensive Python assistant for macOS
Features: Date/Time, Jokes, Equation Solver, App Launcher, Note Taking, and more
"""

import os
import sys
import json
import time
import random
import subprocess
import datetime
import re
import math
import webbrowser
import base64
import hashlib
import urllib.parse
import urllib.request
import socket
import psutil
import threading
import queue
from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple
import platform
import shutil
import tempfile
import zipfile
import csv
import xml.etree.ElementTree as ET


class Sara:
    def __init__(self):
        self.name = "Sara"
        self.version = "1.0.0"
        self.notes_dir = Path.home() / "Documents" / "Sara_Notes"
        self.notes_dir.mkdir(exist_ok=True)
        self.jokes_file = Path(__file__).parent / "jokes.json"
        self._load_jokes()
        
    def _load_jokes(self):
        """Load jokes from file or create default jokes"""
        default_jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "Why did the scarecrow win an award? He was outstanding in his field!",
            "Why don't eggs tell jokes? They'd crack each other up!",
            "What do you call a fake noodle? An impasta!",
            "Why did the math book look so sad? Because it had too many problems!",
            "What do you call a bear with no teeth? A gummy bear!",
            "Why don't skeletons fight each other? They don't have the guts!",
            "What do you call a fish wearing a bowtie? So-fish-ticated!",
            "Why did the coffee file a police report? It got mugged!",
            "What do you call a dinosaur that crashes his car? Tyrannosaurus Wrecks!"
        ]
        
        if not self.jokes_file.exists():
            with open(self.jokes_file, 'w') as f:
                json.dump(default_jokes, f, indent=2)
        
        try:
            with open(self.jokes_file, 'r') as f:
                self.jokes = json.load(f)
        except:
            self.jokes = default_jokes

    def get_date_time(self, format_type: str = "full") -> str:
        """Get current date and time in various formats"""
        now = datetime.datetime.now()
        
        formats = {
            "full": now.strftime("%A, %B %d, %Y at %I:%M:%S %p"),
            "date": now.strftime("%B %d, %Y"),
            "time": now.strftime("%I:%M:%S %p"),
            "iso": now.isoformat(),
            "short": now.strftime("%m/%d/%Y %H:%M"),
            "day": now.strftime("%A"),
            "month": now.strftime("%B"),
            "year": str(now.year)
        }
        
        return formats.get(format_type, formats["full"])

    def tell_joke(self) -> str:
        """Tell a random joke"""
        return random.choice(self.jokes)

    def solve_equation(self, equation: str) -> str:
        """Solve mathematical equations safely"""
        try:
            # Remove spaces and validate input
            equation = equation.replace(" ", "")
            
            # Security: Only allow safe characters
            if not re.match(r'^[0-9+\-*/().\s]+$', equation):
                return "Error: Only basic mathematical operations are allowed (+, -, *, /, parentheses, numbers)"
            
            # Replace common math functions
            equation = equation.replace("^", "**")  # Power operator
            equation = equation.replace("sqrt", "math.sqrt")
            equation = equation.replace("sin", "math.sin")
            equation = equation.replace("cos", "math.cos")
            equation = equation.replace("tan", "math.tan")
            equation = equation.replace("log", "math.log")
            equation = equation.replace("pi", str(math.pi))
            equation = equation.replace("e", str(math.e))
            
            # Evaluate the equation
            result = eval(equation, {"__builtins__": {}, "math": math})
            
            if isinstance(result, float):
                if result.is_integer():
                    result = int(result)
                else:
                    result = round(result, 6)
            
            return f"Result: {result}"
            
        except ZeroDivisionError:
            return "Error: Division by zero is not allowed"
        except Exception as e:
            return f"Error: Could not solve equation - {str(e)}"

    def open_app(self, app_name: str) -> str:
        """Open applications on macOS or web services"""
        try:
            # Web service mappings
            web_services = {
                "youtube": "https://www.youtube.com",
                "chatgpt": "https://chat.openai.com",
                "gemini": "https://gemini.google.com",
                "copilot": "https://github.com/features/copilot",
                "grok": "https://x.com/i/grok",
                "instagram": "https://www.instagram.com",
                "facebook": "https://www.facebook.com",
                "twitter": "https://twitter.com",
                "linkedin": "https://www.linkedin.com",
                "netflix": "https://www.netflix.com",
                "spotify": "https://open.spotify.com",
                "gmail": "https://mail.google.com",
                "google": "https://www.google.com",
                "github": "https://github.com",
                "stackoverflow": "https://stackoverflow.com"
            }
            
            # Common app mappings
            app_mappings = {
                "safari": "Safari",
                "chrome": "Google Chrome",
                "firefox": "Firefox",
                "finder": "Finder",
                "calculator": "Calculator",
                "calendar": "Calendar",
                "mail": "Mail",
                "messages": "Messages",
                "facetime": "FaceTime",
                "photos": "Photos",
                "music": "Music",
                "itunes": "Music",
                "terminal": "Terminal",
                "textedit": "TextEdit",
                "preview": "Preview",
                "notes": "Notes",
                "reminders": "Reminders",
                "maps": "Maps",
                "weather": "Weather",
                "stocks": "Stocks",
                "news": "News",
                "podcasts": "Podcasts",
                "tv": "TV",
                "books": "Books",
                "app store": "App Store",
                "system preferences": "System Preferences",
                "activity monitor": "Activity Monitor",
                "disk utility": "Disk Utility"
            }
            
            app_name_lower = app_name.lower()
            
            # Check if it's a web service first
            if app_name_lower in web_services:
                url = web_services[app_name_lower]
                webbrowser.open(url)
                return f"Opening {app_name.title()} in your default browser..."
            
            # Check if it's a local app
            actual_app_name = app_mappings.get(app_name_lower, app_name)
            
            # Use open command to launch the app
            subprocess.run(["open", "-a", actual_app_name], check=True)
            return f"Opening {actual_app_name}..."
            
        except subprocess.CalledProcessError:
            return f"Could not open {app_name}. Make sure the application is installed."
        except Exception as e:
            return f"Error opening {app_name}: {str(e)}"

    def write_note(self, title: str, content: str) -> str:
        """Write a note to a file"""
        try:
            # Sanitize filename
            safe_title = re.sub(r'[^\w\s-]', '', title).strip()
            safe_title = re.sub(r'[-\s]+', '-', safe_title)
            
            if not safe_title:
                safe_title = f"note_{int(time.time())}"
            
            filename = f"{safe_title}.txt"
            filepath = self.notes_dir / filename
            
            # Add timestamp
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            note_content = f"Created: {timestamp}\n\n{content}"
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(note_content)
            
            return f"Note saved as '{filename}' in {self.notes_dir}"
            
        except Exception as e:
            return f"Error saving note: {str(e)}"

    def list_notes(self) -> str:
        """List all saved notes"""
        try:
            notes = list(self.notes_dir.glob("*.txt"))
            if not notes:
                return "No notes found."
            
            note_list = []
            for note in sorted(notes, key=lambda x: x.stat().st_mtime, reverse=True):
                size = note.stat().st_size
                modified = datetime.datetime.fromtimestamp(note.stat().st_mtime)
                note_list.append(f"• {note.stem} ({size} bytes, modified: {modified.strftime('%Y-%m-%d %H:%M')})")
            
            return "Saved Notes:\n" + "\n".join(note_list)
            
        except Exception as e:
            return f"Error listing notes: {str(e)}"

    def read_note(self, title: str) -> str:
        """Read a specific note"""
        try:
            safe_title = re.sub(r'[^\w\s-]', '', title).strip()
            safe_title = re.sub(r'[-\s]+', '-', safe_title)
            filename = f"{safe_title}.txt"
            filepath = self.notes_dir / filename
            
            if not filepath.exists():
                return f"Note '{title}' not found."
            
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            return f"Note: {title}\n\n{content}"
            
        except Exception as e:
            return f"Error reading note: {str(e)}"

    def delete_note(self, title: str) -> str:
        """Delete a specific note"""
        try:
            safe_title = re.sub(r'[^\w\s-]', '', title).strip()
            safe_title = re.sub(r'[-\s]+', '-', safe_title)
            filename = f"{safe_title}.txt"
            filepath = self.notes_dir / filename
            
            if not filepath.exists():
                return f"Note '{title}' not found."
            
            filepath.unlink()
            return f"Note '{title}' deleted successfully."
            
        except Exception as e:
            return f"Error deleting note: {str(e)}"

    def get_system_info(self) -> str:
        """Get system information"""
        try:
            info = {
                "OS": platform.system(),
                "OS Version": platform.mac_ver()[0],
                "Architecture": platform.machine(),
                "Processor": platform.processor(),
                "Python Version": platform.python_version(),
                "Hostname": platform.node()
            }
            
            result = "System Information:\n"
            for key, value in info.items():
                result += f"{key}: {value}\n"
            
            return result.strip()
            
        except Exception as e:
            return f"Error getting system info: {str(e)}"

    def search_web(self, query: str) -> str:
        """Search the web using default browser"""
        try:
            search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            webbrowser.open(search_url)
            return f"Searching for '{query}' in your default browser..."
        except Exception as e:
            return f"Error opening web search: {str(e)}"

    def get_weather_info(self) -> str:
        """Get weather information (opens weather app)"""
        try:
            subprocess.run(["open", "-a", "Weather"], check=True)
            return "Opening Weather app..."
        except:
            return "Could not open Weather app. You can check weather at weather.com"

    def play_sound(self, sound_type: str = "notification") -> str:
        """Play system sounds"""
        try:
            sounds = {
                "notification": "Glass",
                "success": "Basso",
                "error": "Sosumi",
                "bell": "Ping",
                "pop": "Pop"
            }
            
            sound_name = sounds.get(sound_type.lower(), "Glass")
            subprocess.run(["afplay", f"/System/Library/Sounds/{sound_name}.aiff"], check=True)
            return f"Playing {sound_type} sound..."
        except:
            return f"Could not play {sound_type} sound."

    def create_todo_list(self, items: List[str]) -> str:
        """Create a simple todo list"""
        try:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            todo_content = f"Todo List - Created: {timestamp}\n\n"
            
            for i, item in enumerate(items, 1):
                todo_content += f"{i}. [ ] {item}\n"
            
            filename = f"todo_{int(time.time())}.txt"
            filepath = self.notes_dir / filename
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(todo_content)
            
            return f"Todo list created with {len(items)} items. Saved as '{filename}'"
            
        except Exception as e:
            return f"Error creating todo list: {str(e)}"

    # ==================== AI & PRODUCTIVITY FEATURES ====================
    
    def speak(self, text: str) -> str:
        """Convert text to speech using macOS say command"""
        try:
            subprocess.run(["say", text], check=True)
            return f"Sara said: {text}"
        except Exception as e:
            return f"Error with text-to-speech: {str(e)}"

    def set_reminder(self, message: str, minutes: int = 0, hours: int = 0) -> str:
        """Set a system reminder"""
        try:
            total_seconds = (hours * 3600) + (minutes * 60)
            if total_seconds <= 0:
                return "Please specify a valid time (minutes or hours)"
            
            # Use osascript to create a reminder
            script = f'''
            tell application "Reminders"
                make new reminder with properties {{name:"{message}", remind me date:(current date) + {total_seconds} seconds}}
            end tell
            '''
            subprocess.run(["osascript", "-e", script], check=True)
            return f"Reminder set: '{message}' in {hours}h {minutes}m"
        except Exception as e:
            return f"Error setting reminder: {str(e)}"

    def add_calendar_event(self, title: str, start_time: str, duration: int = 60) -> str:
        """Add an event to Calendar"""
        try:
            script = f'''
            tell application "Calendar"
                tell calendar 1
                    make new event with properties {{summary:"{title}", start date:(current date), end date:(current date) + {duration} * minutes}}
                end tell
            end tell
            '''
            subprocess.run(["osascript", "-e", script], check=True)
            return f"Calendar event added: '{title}' for {duration} minutes"
        except Exception as e:
            return f"Error adding calendar event: {str(e)}"

    def send_email(self, to: str, subject: str, body: str) -> str:
        """Send email using Mail app"""
        try:
            script = f'''
            tell application "Mail"
                set newMessage to make new outgoing message with properties {{subject:"{subject}", content:"{body}"}}
                tell newMessage
                    make new to recipient with properties {{address:"{to}"}}
                    send
                end tell
            end tell
            '''
            subprocess.run(["osascript", "-e", script], check=True)
            return f"Email sent to {to}: {subject}"
        except Exception as e:
            return f"Error sending email: {str(e)}"

    def generate_password(self, length: int = 12, include_symbols: bool = True) -> str:
        """Generate a secure password"""
        try:
            chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
            if include_symbols:
                chars += "!@#$%^&*()_+-=[]{}|;:,.<>?"
            
            password = ''.join(random.choice(chars) for _ in range(length))
            return f"Generated password: {password}"
        except Exception as e:
            return f"Error generating password: {str(e)}"

    def create_qr_code(self, text: str) -> str:
        """Create a QR code (requires qrcode library)"""
        try:
            # This would require: pip install qrcode[pil]
            # For now, return a placeholder
            filename = f"qr_{int(time.time())}.png"
            return f"QR code would be saved as {filename} for: {text[:50]}..."
        except Exception as e:
            return f"Error creating QR code: {str(e)}"

    def organize_files(self, directory: str = None) -> str:
        """Organize files in a directory by type"""
        try:
            if not directory:
                directory = str(Path.home() / "Downloads")
            
            dir_path = Path(directory)
            if not dir_path.exists():
                return f"Directory {directory} does not exist"
            
            # Create organized folders
            folders = {
                'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
                'Documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf'],
                'Videos': ['.mp4', '.avi', '.mov', '.mkv', '.wmv'],
                'Audio': ['.mp3', '.wav', '.flac', '.aac', '.m4a'],
                'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz'],
                'Applications': ['.dmg', '.pkg', '.app']
            }
            
            for folder_name in folders:
                (dir_path / folder_name).mkdir(exist_ok=True)
            
            moved_count = 0
            for file_path in dir_path.iterdir():
                if file_path.is_file():
                    ext = file_path.suffix.lower()
                    for folder_name, extensions in folders.items():
                        if ext in extensions:
                            new_path = dir_path / folder_name / file_path.name
                            if not new_path.exists():
                                shutil.move(str(file_path), str(new_path))
                                moved_count += 1
                            break
            
            return f"Organized {moved_count} files in {directory}"
        except Exception as e:
            return f"Error organizing files: {str(e)}"

    # ==================== ENTERTAINMENT & MEDIA FEATURES ====================
    
    def take_screenshot(self, filename: str = None) -> str:
        """Take a screenshot"""
        try:
            if not filename:
                filename = f"screenshot_{int(time.time())}.png"
            
            filepath = Path.home() / "Desktop" / filename
            subprocess.run(["screencapture", str(filepath)], check=True)
            return f"Screenshot saved as {filename} on Desktop"
        except Exception as e:
            return f"Error taking screenshot: {str(e)}"

    def control_music(self, action: str) -> str:
        """Control music playback"""
        try:
            actions = {
                'play': 'play',
                'pause': 'pause',
                'next': 'next track',
                'previous': 'previous track',
                'stop': 'stop'
            }
            
            if action.lower() not in actions:
                return f"Available actions: {', '.join(actions.keys())}"
            
            script = f'''
            tell application "Music"
                {actions[action.lower()]}
            end tell
            '''
            subprocess.run(["osascript", "-e", script], check=True)
            return f"Music {action} command executed"
        except Exception as e:
            return f"Error controlling music: {str(e)}"

    def get_music_info(self) -> str:
        """Get current music information"""
        try:
            script = '''
            tell application "Music"
                if player state is playing then
                    set trackName to name of current track
                    set artistName to artist of current track
                    set albumName to album of current track
                    return trackName & " by " & artistName & " from " & albumName
                else
                    return "No music is currently playing"
                end if
            end tell
            '''
            result = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
            return result.stdout.strip()
        except Exception as e:
            return f"Error getting music info: {str(e)}"

    def change_wallpaper(self, image_path: str = None) -> str:
        """Change desktop wallpaper"""
        try:
            if not image_path:
                # Use a random image from a collection
                return "Please specify an image path"
            
            script = f'''
            tell application "System Events"
                tell every desktop
                    set picture to "{image_path}"
                end tell
            end tell
            '''
            subprocess.run(["osascript", "-e", script], check=True)
            return f"Wallpaper changed to {image_path}"
        except Exception as e:
            return f"Error changing wallpaper: {str(e)}"

    def get_color_from_screen(self, x: int, y: int) -> str:
        """Get color code from screen coordinates"""
        try:
            # This would require additional tools for color picking
            return f"Color picker would get color at coordinates ({x}, {y})"
        except Exception as e:
            return f"Error getting color: {str(e)}"

    # ==================== COMMUNICATION & SOCIAL FEATURES ====================
    
    def send_sms(self, number: str, message: str) -> str:
        """Send SMS via Messages app"""
        try:
            script = f'''
            tell application "Messages"
                set targetService to 1st service whose service type = iMessage
                set targetBuddy to participant "{number}" of targetService
                send "{message}" to targetBuddy
            end tell
            '''
            subprocess.run(["osascript", "-e", script], check=True)
            return f"SMS sent to {number}: {message[:50]}..."
        except Exception as e:
            return f"Error sending SMS: {str(e)}"

    def make_call(self, number: str) -> str:
        """Make a phone call via FaceTime"""
        try:
            subprocess.run(["open", f"tel:{number}"], check=True)
            return f"Calling {number}..."
        except Exception as e:
            return f"Error making call: {str(e)}"

    def get_news(self, topic: str = "technology") -> str:
        """Get latest news (placeholder for news API)"""
        try:
            # This would require a news API key
            return f"Latest {topic} news would be fetched here. Consider integrating with NewsAPI."
        except Exception as e:
            return f"Error getting news: {str(e)}"

    def check_stock_price(self, symbol: str) -> str:
        """Check stock price (placeholder)"""
        try:
            # This would require a stock API
            return f"Stock price for {symbol} would be fetched here. Consider integrating with Alpha Vantage or Yahoo Finance API."
        except Exception as e:
            return f"Error checking stock price: {str(e)}"

    # ==================== SYSTEM & AUTOMATION FEATURES ====================
    
    def get_system_stats(self) -> str:
        """Get detailed system statistics"""
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            battery = psutil.sensors_battery() if psutil.sensors_battery() else None
            
            stats = f"""System Statistics:
CPU Usage: {cpu_percent}%
Memory Usage: {memory.percent}% ({memory.used // (1024**3)}GB / {memory.total // (1024**3)}GB)
Disk Usage: {disk.percent}% ({disk.used // (1024**3)}GB / {disk.total // (1024**3)}GB)"""
            
            if battery:
                stats += f"\nBattery: {battery.percent}% ({'Charging' if battery.power_plugged else 'Not charging'})"
            
            return stats
        except Exception as e:
            return f"Error getting system stats: {str(e)}"

    def set_volume(self, level: int) -> str:
        """Set system volume (0-100)"""
        try:
            if not 0 <= level <= 100:
                return "Volume level must be between 0 and 100"
            
            script = f'set volume output volume {level}'
            subprocess.run(["osascript", "-e", script], check=True)
            return f"Volume set to {level}%"
        except Exception as e:
            return f"Error setting volume: {str(e)}"

    def set_brightness(self, level: int) -> str:
        """Set screen brightness (0-100)"""
        try:
            if not 0 <= level <= 100:
                return "Brightness level must be between 0 and 100"
            
            script = f'''
            tell application "System Events"
                tell brightness of display 1 to set value to {level / 100}
            end tell
            '''
            subprocess.run(["osascript", "-e", script], check=True)
            return f"Brightness set to {level}%"
        except Exception as e:
            return f"Error setting brightness: {str(e)}"

    def get_wifi_info(self) -> str:
        """Get WiFi network information"""
        try:
            result = subprocess.run(["networksetup", "-getairportnetwork", "en0"], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                return f"WiFi Info: {result.stdout.strip()}"
            else:
                return "Could not get WiFi information"
        except Exception as e:
            return f"Error getting WiFi info: {str(e)}"

    def get_battery_info(self) -> str:
        """Get detailed battery information"""
        try:
            result = subprocess.run(["pmset", "-g", "batt"], capture_output=True, text=True)
            return f"Battery Info:\n{result.stdout}"
        except Exception as e:
            return f"Error getting battery info: {str(e)}"

    def clean_system(self) -> str:
        """Clean system cache and temporary files"""
        try:
            cleaned = 0
            temp_dirs = [
                Path.home() / "Library" / "Caches",
                Path.home() / "Library" / "Logs",
                Path("/tmp"),
                Path("/var/tmp")
            ]
            
            for temp_dir in temp_dirs:
                if temp_dir.exists():
                    for item in temp_dir.iterdir():
                        if item.is_file() and item.stat().st_mtime < time.time() - 86400:  # 1 day old
                            try:
                                item.unlink()
                                cleaned += 1
                            except:
                                pass
            
            return f"System cleanup completed. Removed {cleaned} temporary files."
        except Exception as e:
            return f"Error cleaning system: {str(e)}"

    def find_duplicate_files(self, directory: str = None) -> str:
        """Find duplicate files in a directory"""
        try:
            if not directory:
                directory = str(Path.home() / "Downloads")
            
            dir_path = Path(directory)
            if not dir_path.exists():
                return f"Directory {directory} does not exist"
            
            file_hashes = {}
            duplicates = []
            
            for file_path in dir_path.rglob("*"):
                if file_path.is_file():
                    try:
                        with open(file_path, 'rb') as f:
                            file_hash = hashlib.md5(f.read()).hexdigest()
                        
                        if file_hash in file_hashes:
                            duplicates.append((file_hashes[file_hash], file_path))
                        else:
                            file_hashes[file_hash] = file_path
                    except:
                        pass
            
            if duplicates:
                result = f"Found {len(duplicates)} duplicate files:\n"
                for orig, dup in duplicates:
                    result += f"• {orig.name} and {dup.name}\n"
                return result
            else:
                return "No duplicate files found"
        except Exception as e:
            return f"Error finding duplicates: {str(e)}"

    # ==================== DEVELOPMENT & TECHNICAL FEATURES ====================
    
    def encode_base64(self, text: str) -> str:
        """Encode text to Base64"""
        try:
            encoded = base64.b64encode(text.encode()).decode()
            return f"Base64 encoded: {encoded}"
        except Exception as e:
            return f"Error encoding Base64: {str(e)}"

    def decode_base64(self, encoded_text: str) -> str:
        """Decode Base64 text"""
        try:
            decoded = base64.b64decode(encoded_text).decode()
            return f"Base64 decoded: {decoded}"
        except Exception as e:
            return f"Error decoding Base64: {str(e)}"

    def generate_hash(self, text: str, algorithm: str = "md5") -> str:
        """Generate hash of text"""
        try:
            algorithms = {
                'md5': hashlib.md5,
                'sha1': hashlib.sha1,
                'sha256': hashlib.sha256,
                'sha512': hashlib.sha512
            }
            
            if algorithm.lower() not in algorithms:
                return f"Available algorithms: {', '.join(algorithms.keys())}"
            
            hash_obj = algorithms[algorithm.lower()]()
            hash_obj.update(text.encode())
            return f"{algorithm.upper()} hash: {hash_obj.hexdigest()}"
        except Exception as e:
            return f"Error generating hash: {str(e)}"

    def ping_host(self, host: str) -> str:
        """Ping a host"""
        try:
            result = subprocess.run(["ping", "-c", "4", host], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                return f"Ping to {host}:\n{result.stdout}"
            else:
                return f"Could not ping {host}"
        except Exception as e:
            return f"Error pinging {host}: {str(e)}"

    def check_port(self, host: str, port: int) -> str:
        """Check if a port is open on a host"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3)
            result = sock.connect_ex((host, port))
            sock.close()
            
            if result == 0:
                return f"Port {port} on {host} is OPEN"
            else:
                return f"Port {port} on {host} is CLOSED"
        except Exception as e:
            return f"Error checking port: {str(e)}"

    def url_shorten(self, url: str) -> str:
        """Shorten a URL (placeholder)"""
        try:
            # This would require a URL shortening service API
            return f"URL shortening would be implemented here for: {url}"
        except Exception as e:
            return f"Error shortening URL: {str(e)}"

    def check_website_status(self, url: str) -> str:
        """Check if a website is online"""
        try:
            if not url.startswith(('http://', 'https://')):
                url = 'https://' + url
            
            response = urllib.request.urlopen(url, timeout=10)
            status_code = response.getcode()
            
            if status_code == 200:
                return f"✅ {url} is ONLINE (Status: {status_code})"
            else:
                return f"⚠️ {url} returned status code: {status_code}"
        except Exception as e:
            return f"❌ {url} is OFFLINE or unreachable: {str(e)}"

    def dns_lookup(self, domain: str) -> str:
        """Perform DNS lookup"""
        try:
            ip = socket.gethostbyname(domain)
            return f"DNS lookup for {domain}: {ip}"
        except Exception as e:
            return f"Error looking up {domain}: {str(e)}"

    def get_network_speed(self) -> str:
        """Get network speed (placeholder)"""
        try:
            # This would require speedtest-cli library
            return "Network speed test would be implemented here. Consider using speedtest-cli library."
        except Exception as e:
            return f"Error testing network speed: {str(e)}"

    # ==================== CREATIVE & DESIGN FEATURES ====================
    
    def generate_color_palette(self, base_color: str = None) -> str:
        """Generate a color palette"""
        try:
            if not base_color:
                colors = [
                    "#FF6B6B", "#4ECDC4", "#45B7D1", "#96CEB4", "#FFEAA7",
                    "#DDA0DD", "#98D8C8", "#F7DC6F", "#BB8FCE", "#85C1E9"
                ]
            else:
                # Generate variations of base color
                colors = [base_color, base_color + "80", base_color + "40"]
            
            palette = "Generated Color Palette:\n"
            for i, color in enumerate(colors, 1):
                palette += f"{i}. {color}\n"
            
            return palette
        except Exception as e:
            return f"Error generating color palette: {str(e)}"

    def create_gradient(self, color1: str, color2: str) -> str:
        """Create CSS gradient"""
        try:
            gradient = f"CSS Gradient:\nbackground: linear-gradient(45deg, {color1}, {color2});"
            return gradient
        except Exception as e:
            return f"Error creating gradient: {str(e)}"

    def generate_ascii_art(self, text: str) -> str:
        """Generate ASCII art from text"""
        try:
            # Simple ASCII art generator
            ascii_art = f"""
╔{'═' * (len(text) + 2)}╗
║ {text} ║
╚{'═' * (len(text) + 2)}╝
            """
            return ascii_art
        except Exception as e:
            return f"Error generating ASCII art: {str(e)}"

    def get_emoji(self, keyword: str) -> str:
        """Get emoji by keyword"""
        try:
            emoji_dict = {
                'happy': '😊', 'sad': '😢', 'love': '❤️', 'fire': '🔥',
                'thumbs': '👍', 'star': '⭐', 'heart': '💖', 'laugh': '😂',
                'cool': '😎', 'thinking': '🤔', 'wow': '😮', 'angry': '😠',
                'sleep': '😴', 'party': '🎉', 'music': '🎵', 'food': '🍕',
                'coffee': '☕', 'book': '📚', 'computer': '💻', 'phone': '📱'
            }
            
            if keyword.lower() in emoji_dict:
                return f"Emoji for '{keyword}': {emoji_dict[keyword.lower()]}"
            else:
                return f"Available emojis: {', '.join(emoji_dict.keys())}"
        except Exception as e:
            return f"Error getting emoji: {str(e)}"

    # ==================== SECURITY & PRIVACY FEATURES ====================
    
    def encrypt_text(self, text: str, key: str) -> str:
        """Simple text encryption"""
        try:
            # Simple XOR encryption (not for production use)
            encrypted = ''.join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(text))
            encoded = base64.b64encode(encrypted.encode()).decode()
            return f"Encrypted text: {encoded}"
        except Exception as e:
            return f"Error encrypting text: {str(e)}"

    def decrypt_text(self, encrypted_text: str, key: str) -> str:
        """Simple text decryption"""
        try:
            decoded = base64.b64decode(encrypted_text).decode()
            decrypted = ''.join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(decoded))
            return f"Decrypted text: {decrypted}"
        except Exception as e:
            return f"Error decrypting text: {str(e)}"

    def generate_2fa_code(self, secret: str) -> str:
        """Generate 2FA code (placeholder)"""
        try:
            # This would require pyotp library for proper TOTP implementation
            return f"2FA code generation would be implemented here for secret: {secret[:10]}..."
        except Exception as e:
            return f"Error generating 2FA code: {str(e)}"

    def check_vpn_status(self) -> str:
        """Check VPN connection status"""
        try:
            # Check for common VPN interfaces
            result = subprocess.run(["ifconfig"], capture_output=True, text=True)
            vpn_interfaces = ['tun', 'tap', 'ppp', 'utun']
            
            for interface in vpn_interfaces:
                if interface in result.stdout:
                    return f"VPN appears to be active (found {interface} interface)"
            
            return "No VPN connection detected"
        except Exception as e:
            return f"Error checking VPN status: {str(e)}"

    def secure_delete_file(self, file_path: str) -> str:
        """Securely delete a file"""
        try:
            path = Path(file_path)
            if not path.exists():
                return f"File {file_path} does not exist"
            
            # Overwrite file with random data before deletion
            with open(path, 'r+b') as f:
                f.seek(0)
                f.write(os.urandom(path.stat().st_size))
            
            path.unlink()
            return f"File {file_path} securely deleted"
        except Exception as e:
            return f"Error securely deleting file: {str(e)}"

    def help(self) -> str:
        """Show help information"""
        help_text = f"""
{self.name} v{self.version} - Available Commands:

📅 Date & Time:
  • date/time [format] - Get current date/time (formats: full, date, time, iso, short, day, month, year)

😄 Entertainment:
  • joke - Tell a random joke

🧮 Math:
  • solve <equation> - Solve mathematical equations (e.g., solve 2+2, solve sqrt(16))

📱 Apps & Web Services:
  • open <app_name> - Open applications or web services
  • Local Apps: safari, chrome, finder, calculator, terminal, etc.
  • Web Services: youtube, chatgpt, gemini, copilot, grok, instagram, facebook, twitter, linkedin, netflix, spotify, gmail, google, github, stackoverflow

📝 Notes:
  • write <title> <content> - Write a note
  • list notes - List all saved notes
  • read <title> - Read a specific note
  • delete <title> - Delete a specific note

🤖 AI & Productivity:
  • speak <text> - Convert text to speech
  • reminder <message> <minutes> <hours> - Set a reminder
  • calendar <title> <duration> - Add calendar event
  • email <to> <subject> <body> - Send email
  • password [length] [symbols] - Generate secure password
  • qr <text> - Create QR code
  • organize [directory] - Organize files by type

🎵 Entertainment & Media:
  • screenshot [filename] - Take screenshot
  • music <action> - Control music (play, pause, next, previous, stop)
  • music info - Get current music information
  • wallpaper <image_path> - Change desktop wallpaper
  • color <x> <y> - Get color from screen coordinates

💬 Communication & Social:
  • sms <number> <message> - Send SMS
  • call <number> - Make phone call
  • news [topic] - Get latest news
  • stock <symbol> - Check stock price

🔧 System & Automation:
  • stats - Get detailed system statistics
  • volume <level> - Set system volume (0-100)
  • brightness <level> - Set screen brightness (0-100)
  • wifi - Get WiFi information
  • battery - Get battery information
  • clean - Clean system cache and temp files
  • duplicates [directory] - Find duplicate files

💻 Development & Technical:
  • encode64 <text> - Encode text to Base64
  • decode64 <text> - Decode Base64 text
  • hash <text> [algorithm] - Generate hash (md5, sha1, sha256, sha512)
  • ping <host> - Ping a host
  • port <host> <port> - Check if port is open
  • url <url> - Shorten URL
  • status <url> - Check website status
  • dns <domain> - Perform DNS lookup
  • speed - Get network speed

🎨 Creative & Design:
  • palette [color] - Generate color palette
  • gradient <color1> <color2> - Create CSS gradient
  • ascii <text> - Generate ASCII art
  • emoji <keyword> - Get emoji by keyword

🔐 Security & Privacy:
  • encrypt <text> <key> - Encrypt text
  • decrypt <text> <key> - Decrypt text
  • 2fa <secret> - Generate 2FA code
  • vpn - Check VPN status
  • secure <file_path> - Securely delete file

🔧 Utilities:
  • system info - Get system information
  • search <query> - Search the web
  • weather - Open weather app
  • sound [type] - Play system sounds (notification, success, error, bell, pop)
  • todo <item1,item2,...> - Create a todo list

📚 General:
  • help - Show this help message
  • quit/exit - Exit the assistant

Examples:
  • date time
  • solve 2*3+4
  • open youtube
  • speak "Hello world"
  • screenshot
  • music play
  • stats
  • volume 50
  • encode64 "Hello"
  • palette
  • emoji happy
"""
        return help_text.strip()

    def process_command(self, command: str) -> str:
        """Process user commands"""
        parts = command.strip().lower().split()
        if not parts:
            return "Please enter a command. Type 'help' for available commands."
        
        cmd = parts[0]
        args = parts[1:] if len(parts) > 1 else []
        
        # Date and time commands
        if cmd in ["date", "time"]:
            format_type = args[0] if args else "full"
            return self.get_date_time(format_type)
        
        # Joke command
        elif cmd == "joke":
            return self.tell_joke()
        
        # Math solver
        elif cmd == "solve":
            if not args:
                return "Please provide an equation to solve. Example: solve 2+2"
            equation = " ".join(args)
            return self.solve_equation(equation)
        
        # App opening
        elif cmd == "open":
            if not args:
                return "Please specify an app to open. Example: open safari"
            app_name = " ".join(args)
            return self.open_app(app_name)
        
        # Note commands
        elif cmd == "write":
            if len(args) < 2:
                return "Please provide a title and content. Example: write 'My Note' 'This is the content'"
            title = args[0].strip('"\'')
            content = " ".join(args[1:]).strip('"\'')
            return self.write_note(title, content)
        
        elif cmd == "list" and "notes" in command:
            return self.list_notes()
        
        elif cmd == "read":
            if not args:
                return "Please specify a note title to read."
            title = " ".join(args).strip('"\'')
            return self.read_note(title)
        
        elif cmd == "delete":
            if not args:
                return "Please specify a note title to delete."
            title = " ".join(args).strip('"\'')
            return self.delete_note(title)
        
        # System info
        elif cmd in ["system", "info"] and "info" in command:
            return self.get_system_info()
        
        # Web search
        elif cmd == "search":
            if not args:
                return "Please provide a search query."
            query = " ".join(args)
            return self.search_web(query)
        
        # Weather
        elif cmd == "weather":
            return self.get_weather_info()
        
        # Sound
        elif cmd == "sound":
            sound_type = args[0] if args else "notification"
            return self.play_sound(sound_type)
        
        # Todo list
        elif cmd == "todo":
            if not args:
                return "Please provide todo items separated by commas."
            items = [item.strip() for item in " ".join(args).split(",")]
            return self.create_todo_list(items)
        
        # AI & Productivity Features
        elif cmd == "speak":
            if not args:
                return "Please provide text to speak."
            text = " ".join(args)
            return self.speak(text)
        
        elif cmd == "reminder":
            if len(args) < 3:
                return "Please provide: reminder <message> <minutes> <hours>"
            message = args[0]
            minutes = int(args[1]) if args[1].isdigit() else 0
            hours = int(args[2]) if args[2].isdigit() else 0
            return self.set_reminder(message, minutes, hours)
        
        elif cmd == "calendar":
            if len(args) < 2:
                return "Please provide: calendar <title> <duration>"
            title = args[0]
            duration = int(args[1]) if args[1].isdigit() else 60
            return self.add_calendar_event(title, "", duration)
        
        elif cmd == "email":
            if len(args) < 3:
                return "Please provide: email <to> <subject> <body>"
            to = args[0]
            subject = args[1]
            body = " ".join(args[2:])
            return self.send_email(to, subject, body)
        
        elif cmd == "password":
            length = int(args[0]) if args and args[0].isdigit() else 12
            symbols = args[1].lower() == "true" if len(args) > 1 else True
            return self.generate_password(length, symbols)
        
        elif cmd == "qr":
            if not args:
                return "Please provide text for QR code."
            text = " ".join(args)
            return self.create_qr_code(text)
        
        elif cmd == "organize":
            directory = args[0] if args else None
            return self.organize_files(directory)
        
        # Entertainment & Media Features
        elif cmd == "screenshot":
            filename = args[0] if args else None
            return self.take_screenshot(filename)
        
        elif cmd == "music":
            if not args:
                return "Please provide music action: play, pause, next, previous, stop, info"
            if args[0] == "info":
                return self.get_music_info()
            else:
                return self.control_music(args[0])
        
        elif cmd == "wallpaper":
            if not args:
                return "Please provide image path."
            image_path = args[0]
            return self.change_wallpaper(image_path)
        
        elif cmd == "color":
            if len(args) < 2:
                return "Please provide: color <x> <y>"
            x, y = int(args[0]), int(args[1])
            return self.get_color_from_screen(x, y)
        
        # Communication & Social Features
        elif cmd == "sms":
            if len(args) < 2:
                return "Please provide: sms <number> <message>"
            number = args[0]
            message = " ".join(args[1:])
            return self.send_sms(number, message)
        
        elif cmd == "call":
            if not args:
                return "Please provide phone number."
            number = args[0]
            return self.make_call(number)
        
        elif cmd == "news":
            topic = args[0] if args else "technology"
            return self.get_news(topic)
        
        elif cmd == "stock":
            if not args:
                return "Please provide stock symbol."
            symbol = args[0]
            return self.check_stock_price(symbol)
        
        # System & Automation Features
        elif cmd == "stats":
            return self.get_system_stats()
        
        elif cmd == "volume":
            if not args:
                return "Please provide volume level (0-100)."
            level = int(args[0])
            return self.set_volume(level)
        
        elif cmd == "brightness":
            if not args:
                return "Please provide brightness level (0-100)."
            level = int(args[0])
            return self.set_brightness(level)
        
        elif cmd == "wifi":
            return self.get_wifi_info()
        
        elif cmd == "battery":
            return self.get_battery_info()
        
        elif cmd == "clean":
            return self.clean_system()
        
        elif cmd == "duplicates":
            directory = args[0] if args else None
            return self.find_duplicate_files(directory)
        
        # Development & Technical Features
        elif cmd == "encode64":
            if not args:
                return "Please provide text to encode."
            text = " ".join(args)
            return self.encode_base64(text)
        
        elif cmd == "decode64":
            if not args:
                return "Please provide Base64 text to decode."
            text = " ".join(args)
            return self.decode_base64(text)
        
        elif cmd == "hash":
            if len(args) < 1:
                return "Please provide: hash <text> [algorithm]"
            text = args[0]
            algorithm = args[1] if len(args) > 1 else "md5"
            return self.generate_hash(text, algorithm)
        
        elif cmd == "ping":
            if not args:
                return "Please provide host to ping."
            host = args[0]
            return self.ping_host(host)
        
        elif cmd == "port":
            if len(args) < 2:
                return "Please provide: port <host> <port>"
            host = args[0]
            port = int(args[1])
            return self.check_port(host, port)
        
        elif cmd == "url":
            if not args:
                return "Please provide URL to shorten."
            url = args[0]
            return self.url_shorten(url)
        
        elif cmd == "status":
            if not args:
                return "Please provide URL to check."
            url = args[0]
            return self.check_website_status(url)
        
        elif cmd == "dns":
            if not args:
                return "Please provide domain to lookup."
            domain = args[0]
            return self.dns_lookup(domain)
        
        elif cmd == "speed":
            return self.get_network_speed()
        
        # Creative & Design Features
        elif cmd == "palette":
            base_color = args[0] if args else None
            return self.generate_color_palette(base_color)
        
        elif cmd == "gradient":
            if len(args) < 2:
                return "Please provide: gradient <color1> <color2>"
            color1, color2 = args[0], args[1]
            return self.create_gradient(color1, color2)
        
        elif cmd == "ascii":
            if not args:
                return "Please provide text for ASCII art."
            text = " ".join(args)
            return self.generate_ascii_art(text)
        
        elif cmd == "emoji":
            if not args:
                return "Please provide emoji keyword."
            keyword = args[0]
            return self.get_emoji(keyword)
        
        # Security & Privacy Features
        elif cmd == "encrypt":
            if len(args) < 2:
                return "Please provide: encrypt <text> <key>"
            text = args[0]
            key = args[1]
            return self.encrypt_text(text, key)
        
        elif cmd == "decrypt":
            if len(args) < 2:
                return "Please provide: decrypt <text> <key>"
            text = args[0]
            key = args[1]
            return self.decrypt_text(text, key)
        
        elif cmd == "2fa":
            if not args:
                return "Please provide 2FA secret."
            secret = args[0]
            return self.generate_2fa_code(secret)
        
        elif cmd == "vpn":
            return self.check_vpn_status()
        
        elif cmd == "secure":
            if not args:
                return "Please provide file path to securely delete."
            file_path = args[0]
            return self.secure_delete_file(file_path)
        
        # Help
        elif cmd == "help":
            return self.help()
        
        # Exit
        elif cmd in ["quit", "exit"]:
            return "Goodbye! 👋"
        
        else:
            return f"Unknown command: {cmd}. Type 'help' for available commands."


def main():
    """Main function to run the assistant"""
    assistant = Sara()
    
    print(f"🤖 Welcome to {assistant.name} v{assistant.version}!")
    print("Type 'help' for available commands or 'quit' to exit.\n")
    
    while True:
        try:
            command = input("Sara> ").strip()
            
            if not command:
                continue
            
            result = assistant.process_command(command)
            print(f"\n{result}\n")
            
            # Check for exit command
            if result == "Goodbye! 👋":
                break
                
        except KeyboardInterrupt:
            print("\n\nGoodbye! 👋")
            break
        except EOFError:
            print("\n\nGoodbye! 👋")
            break
        except Exception as e:
            print(f"\nError: {str(e)}\n")


if __name__ == "__main__":
    main()






