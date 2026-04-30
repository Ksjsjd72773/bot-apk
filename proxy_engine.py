import socket
import select
import requests
import threading
import re
import time
import struct
import random
import urllib3
from datetime import datetime

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

SOCKS_VERSION = 5

# Global variables
spam_room = False
spam_inv = False
get_room_code = None
packet_start = None
recode_packet = False


def Decrypted_id(id_value):
    url = f"https://besto-api-enc.vercel.app/Enc/{id_value}?Key=Besto-K7J9"
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.text
            encrypted_part = data.split("EncryPted Id : ")[1].split("\n")[0].strip()
            return encrypted_part
        else:
            return f"{id_value}"
    except:
        return f"{id_value}"


def get_random_color():
    color = random.choice([
        "[c\u064f][b\u064e][FF0000]",
        "[c\u064f][b\u064e][00FF00]",
        "[c\u064f][b\u064e][0000FF]",
        "[c\u064f][b\u064e][FFFF00]",
        "[c\u064f][b\u064e][FFA500]",
        "[c\u064f][b\u064e][800080]",
        "[c\u064f][b\u064e][808080]",
        "[c\u064f][b\u064e][FFD700]",
        "[c\u064f][b\u064e][00FFFF]",
        "[c\u064f][b\u064e][FF1493]",
        "[c\u064f][b\u064e][8A2BE2]",
        "[c\u064f][b\u064e][A52A2A]",
        "[c\u064f][b\u064e][DC143C]",
        "[c\u064f][b\u064e][00CED1]",
        "[c\u064f][b\u064e][FF4500]",
        "[c\u064f][b\u064e][2E8B57]",
        "[c\u064f][b\u064e][ADFF2F]",
        "[c\u064f][b\u064e][4682B4]",
        "[c\u064f][b\u064e][40E0D0]",
        "[c\u064f][b\u064e][DA70D6]",
        "[c\u064f][b\u064e][F4A460]",
        "[c\u064f][b\u064e][FF6347]",
        "[c\u064f][b\u064e][7FFF00]",
        "[c\u064f][b\u064e][BA55D3]",
        "[c\u064f][b\u064e][FF69B4]",
        "[c\u064f][b\u064e][E9967A]",
    ])
    return color


def gen_squad(clisocks, packet):
    header = packet[0:62]
    lastpacket = packet[64:]
    squadcount = "04"
    NewSquadData = header + squadcount + lastpacket
    clisocks.send(bytes.fromhex(NewSquadData))


def gen_msg4(packet, content):
    content = content.encode("utf-8")
    content = content.hex()
    header = packet[0:8]
    packetLength = packet[8:10]
    packetBody = packet[10:32]
    pyloadbodyLength = packet[32:34]
    pyloadbody2 = packet[34:62]
    pyloadlength = packet[62:64]
    pyloadtext = re.findall(r"{}(.*?)28".format(pyloadlength), packet[50:])[0]
    pyloadTile = packet[int(int(len(pyloadtext)) + 64):]
    NewTextLength = (hex((int(f"0x{pyloadlength}", 16) - int(len(pyloadtext) // 2)) + int(len(content) // 2))[2:])
    if len(NewTextLength) == 1:
        NewTextLength = "0" + str(NewTextLength)
    NewpaketLength = hex(((int(f"0x{packetLength}", 16) - int((len(pyloadtext)) // 2))) + int(len(content) // 2))[2:]
    NewPyloadLength = hex(((int(f"0x{pyloadbodyLength}", 16) - int(len(pyloadtext) // 2))) + int(len(content) // 2))[2:]
    NewMsgPacket = header + NewpaketLength + packetBody + NewPyloadLength + pyloadbody2 + NewTextLength + content + pyloadTile
    return str(NewMsgPacket)


def gen_msgv3(packet, replay):
    replay = replay.encode('utf-8')
    replay = replay.hex()
    hedar = packet[0:8]
    packetLength = packet[8:10]
    paketBody = packet[10:32]
    pyloadbodyLength = packet[32:34]
    pyloadbody2 = packet[34:60]
    pyloadlength = packet[60:62]
    pyloadtext = re.findall(r'{}(.*?)28'.format(pyloadlength), packet[50:])[0]
    pyloadTile = packet[int(int(len(pyloadtext)) + 62):]
    NewTextLength = (hex((int(f'0x{pyloadlength}', 16) - int(len(pyloadtext) // 2)) + int(len(replay) // 2))[2:])
    if len(NewTextLength) == 1:
        NewTextLength = "0" + str(NewTextLength)
    NewpaketLength = hex(((int(f'0x{packetLength}', 16) - int((len(pyloadtext)) // 2))) + int(len(replay) // 2))[2:]
    NewPyloadLength = hex(((int(f'0x{pyloadbodyLength}', 16) - int(len(pyloadtext) // 2))) + int(len(replay) // 2))[2:]
    finallyPacket = hedar + NewpaketLength + paketBody + NewPyloadLength + pyloadbody2 + NewTextLength + replay + pyloadTile
    return str(finallyPacket)


def Clan(replay, packet):
    replay = replay.encode('utf-8')
    replay = replay.hex()
    hedar = packet[0:8]
    packetLength = packet[8:10]
    paketBody = packet[10:32]
    pyloadbodyLength = packet[32:34]
    pyloadbody2 = packet[34:64]
    if "googleusercontent" in str(bytes.fromhex(packet)):
        pyloadlength = packet[64:68]
        pyloadtext = re.findall(r'{}(.*?)28'.format(pyloadlength), packet[50:])[0]
        pyloadTile = packet[int(int(len(pyloadtext)) + 68):]
    elif "https" in str(bytes.fromhex(packet)) and "googleusercontent" not in str(bytes.fromhex(packet)):
        pyloadlength = packet[64:68]
        pyloadtext = re.findall(r'{}(.*?)28'.format(pyloadlength), packet[50:])[0]
        pyloadTile = packet[int(int(len(pyloadtext)) + 68):]
    else:
        pyloadlength = packet[64:66]
        pyloadtext = re.findall(r'{}(.*?)28'.format(pyloadlength), packet[50:])[0]
        pyloadTile = packet[int(int(len(pyloadtext)) + 66):]
    NewTextLength = (hex((int(f'0x{pyloadlength}', 16) - int(len(pyloadtext) // 2)) + int(len(replay) // 2))[2:])
    if len(NewTextLength) == 1:
        NewTextLength = "0" + str(NewTextLength)
    NewpaketLength = hex(((int(f'0x{packetLength}', 16) - int(len(pyloadtext) // 2)) - int(len(pyloadlength))) + int(len(replay) // 2) + int(len(NewTextLength)))[2:]
    NewPyloadLength = hex(((int(f'0x{pyloadbodyLength}', 16) - int(len(pyloadtext) // 2)) - int(len(pyloadlength))) + int(len(replay) // 2) + int(len(NewTextLength)))[2:]
    finallyPacket = hedar + NewpaketLength + paketBody + NewPyloadLength + pyloadbody2 + NewTextLength + replay + pyloadTile
    return finallyPacket


def send_msg_friends(replay, packet):
    replay = replay.encode('utf-8')
    replay = replay.hex()
    hd = packet[0:8]
    packetLength = packet[8:10]
    paketBody = packet[10:32]
    pyloadbodyLength = packet[32:34]
    pyloadbody2 = packet[34:60]
    pyloadlength = packet[60:62]
    pyloadtext = re.findall(r'{}(.*?)28'.format(pyloadlength), packet[50:])[0]
    Tipy = packet[int(int(len(pyloadtext)) + 62):]
    NewTextLength = (hex((int(f'0x{pyloadlength}', 16) - int(len(pyloadtext) // 2)) + int(len(replay) // 2))[2:])
    if len(NewTextLength) == 1:
        NewTextLength = "0" + str(NewTextLength)
    Nepalh = hex(((int(f'0x{packetLength}', 16) - int((len(pyloadtext)) // 2))) + int(len(replay) // 2))[2:]
    Nepylh = hex(((int(f'0x{pyloadbodyLength}', 16) - int(len(pyloadtext) // 2))) + int(len(replay) // 2))[2:]
    st_pack = hd + Nepalh + paketBody + Nepylh + pyloadbody2 + NewTextLength + replay + Tipy
    return st_pack


def send_msg_clan(replay, packet):
    replay = replay.encode('utf-8')
    replay = replay.hex()
    hd = packet[0:8]
    packetLength = packet[8:10]
    paketBody = packet[10:32]
    pyloadbodyLength = packet[32:34]
    pyloadbody2 = packet[34:64]
    if "googleusercontent" in str(bytes.fromhex(packet)):
        pyloadlength = packet[64:68]
        pyloadtext = re.findall(r'{}(.*?)28'.format(pyloadlength), packet[50:])[0]
        Tipy = packet[int(int(len(pyloadtext)) + 68):]
    elif "https" in str(bytes.fromhex(packet)) and "googleusercontent" not in str(bytes.fromhex(packet)):
        pyloadlength = packet[64:68]
        pyloadtext = re.findall(r'{}(.*?)28'.format(pyloadlength), packet[50:])[0]
        Tipy = packet[int(int(len(pyloadtext)) + 68):]
    else:
        pyloadlength = packet[64:66]
        pyloadtext = re.findall(r'{}(.*?)28'.format(pyloadlength), packet[50:])[0]
        Tipy = packet[int(int(len(pyloadtext)) + 66):]
    NewTextLength = (hex((int(f'0x{pyloadlength}', 16) - int(len(pyloadtext) // 2)) + int(len(replay) // 2))[2:])
    if len(NewTextLength) == 1:
        NewTextLength = "0" + str(NewTextLength)
    NewpaketLength = hex(((int(f'0x{packetLength}', 16) - int(len(pyloadtext) // 2)) - int(len(pyloadlength))) + int(len(replay) // 2) + int(len(NewTextLength)))[2:]
    NewPyloadLength = hex(((int(f'0x{pyloadbodyLength}', 16) - int(len(pyloadtext) // 2)) - int(len(pyloadlength))) + int(len(replay) // 2) + int(len(NewTextLength)))[2:]
    st_pack = hd + NewpaketLength + paketBody + NewPyloadLength + pyloadbody2 + NewTextLength + replay + Tipy
    return st_pack


def gen_msg(packet, content):
    content = content.encode("utf-8")
    content = content.hex()
    header = packet[0:8]
    packetLength = packet[8:10]
    packetBody = packet[10:32]
    pyloadbodyLength = packet[32:34]
    pyloadbody2 = packet[34:62]
    pyloadlength = packet[62:64]
    pyloadtext = re.findall(r"{}(.*?)28".format(pyloadlength), packet[50:])[0]
    pyloadTile = packet[int(int(len(pyloadtext)) + 64):]
    NewTextLength = (hex((int(f"0x{pyloadlength}", 16) - int(len(pyloadtext) // 2)) + int(len(content) // 2))[2:])
    if len(NewTextLength) == 1:
        NewTextLength = "0" + str(NewTextLength)
    NewpaketLength = hex(((int(f"0x{packetLength}", 16) - int((len(pyloadtext)) // 2))) + int(len(content) // 2))[2:]
    NewPyloadLength = hex(((int(f"0x{pyloadbodyLength}", 16) - int(len(pyloadtext) // 2))) + int(len(content) // 2))[2:]
    NewMsgPacket = header + NewpaketLength + packetBody + NewPyloadLength + pyloadbody2 + NewTextLength + content + pyloadTile
    return str(NewMsgPacket)


def gen_msgv2(packet, replay):
    replay = replay.encode('utf-8')
    replay = replay.hex()
    hedar = packet[0:8]
    packetLength = packet[8:10]
    paketBody = packet[10:32]
    pyloadbodyLength = packet[32:34]
    pyloadbody2 = packet[34:60]
    pyloadlength = packet[60:62]
    pyloadtext = re.findall(r'{}(.*?)28'.format(pyloadlength), packet[50:])[0]
    pyloadTile = packet[int(int(len(pyloadtext)) + 62):]
    NewTextLength = (hex((int(f'0x{pyloadlength}', 16) - int(len(pyloadtext) // 2)) + int(len(replay) // 2))[2:])
    if len(NewTextLength) == 1:
        NewTextLength = "0" + str(NewTextLength)
    NewpaketLength = hex(((int(f'0x{packetLength}', 16) - int((len(pyloadtext)) // 2))) + int(len(replay) // 2))[2:]
    NewPyloadLength = hex(((int(f'0x{pyloadbodyLength}', 16) - int(len(pyloadtext) // 2))) + int(len(replay) // 2))[2:]
    finallyPacket = hedar + NewpaketLength + paketBody + NewPyloadLength + pyloadbody2 + NewTextLength + replay + pyloadTile
    return str(finallyPacket)


def send_msg(sock, packet, content, delay):
    time.sleep(delay)
    try:
        sock.send(bytes.fromhex(gen_msg(packet, content)))
        sock.send(bytes.fromhex(gen_msgv2(packet, content)))
    except Exception as e:
        pass


def adjust_text_length(text, target_length=22, fill_char="20"):
    if len(text) > target_length:
        return text[:target_length]
    elif len(text) < target_length:
        fill_length = target_length - len(text)
        return text + (fill_char * (fill_length // len(fill_char)))[:fill_length]
    else:
        return text


def get_status(user_id):
    try:
        r = requests.get(f'https://ff.garena.com/api/antihack/check_banned?lang=en&uid={user_id}', timeout=5)
        if "0" in r.text:
            return f"{get_random_color()}PLAYER STATUS: {get_random_color()} Account Clear!"
        else:
            return f"{get_random_color()}PLAYER STATUS: {get_random_color()} Account Ban!"
    except Exception as e:
        return f"Error checking status: {e}"


def get_player_info(user_id):
    try:
        cookies = {
            '_ga': 'GA1.1.2123120599.1674510784',
            '_fbp': 'fb.1.1674510785537.363500115',
            '_ga_7JZFJ14B0B': 'GS1.1.1674510784.1.1.1674510789.0.0.0',
            'source': 'mb',
            'region': 'MA',
            'language': 'ar',
            '_ga_TVZ1LG7BEB': 'GS1.1.1674930050.3.1.1674930171.0.0.0',
            'datadome': '6h5F5cx_GpbuNtAkftMpDjsbLcL3op_5W5Z-npxeT_qcEe_7pvil2EuJ6l~JlYDxEALeyvKTz3~LyC1opQgdP~7~UDJ0jYcP5p20IQlT3aBEIKDYLH~cqdfXnnR6FAL0',
            'session_key': 'efwfzwesi9ui8drux4pmqix4cosane0y',
        }
        headers = {
            'Accept-Language': 'en-US,en;q=0.9',
            'Connection': 'keep-alive',
            'Origin': 'https://shop2game.com',
            'Referer': 'https://shop2game.com/app/100067/idlogin',
            'Sec-Fetch-Dest': 'empty',
            'Sec-Fetch-Mode': 'cors',
            'Sec-Fetch-Site': 'same-origin',
            'User-Agent': 'Mozilla/5.0 (Linux; Android 11; Redmi Note 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/107.0.0.0 Mobile Safari/537.36',
            'accept': 'application/json',
            'content-type': 'application/json',
            'sec-ch-ua': '"Chromium";v="107", "Not=A?Brand";v="24"',
            'sec-ch-ua-mobile': '?1',
            'sec-ch-ua-platform': '"Android"',
            'x-datadome-clientid': '20ybNpB7Icy69F~RH~hbsvm6XFZADUC-2_--r5gBq49C8uqabutQ8DV_IZp0cw2y5Erk-KbiNZa-rTk1PKC900mf3lpvEP~95Pmut_FlHnIXqxqC4znsakWbqSX3gGlg',
        }
        json_data = {
            'app_id': 100067,
            'login_id': str(user_id),
            'app_server_id': 0,
        }
        response = requests.post(
            'https://shop2game.com/api/auth/player_id_login',
            cookies=cookies,
            headers=headers,
            json=json_data,
            timeout=5
        )
        if response.status_code == 200:
            player_info = response.json()
            if 'region' in player_info and 'nickname' in player_info:
                return {
                    "region": f"{get_random_color()}PLAYER REGION: {player_info['region']}",
                    "nickname": f"{get_random_color()}PLAYER NAME: {player_info['nickname']}"
                }
            else:
                return {"error": "Invalid response format"}
        else:
            return {"error": f"Failed to fetch player info: {response.status_code}"}
    except Exception as e:
        return {"error": f"Error fetching player info: {e}"}


def getname(Id):
    url = "https://shop2game.com/api/auth/player_id_login"
    headers = {
        "Accept": "application/json",
        "Accept-Encoding": "gzip, deflate, br",
        "Accept-Language": "en-US,en;q=0.9,en;q=0.8",
        "Content-Type": "application/json",
        "Origin": "https://shop2game.com",
        "Referer": "https://shop2game.com/app",
        "sec-ch-ua": '"Google Chrome";v="111", "Not(A:Brand";v="8", "Chromium";v="111"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "Windows",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-origin",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36",
        "x-datadome-clientid": "10BIK2pOeN3Cw42~iX48rEAd2OmRt6MZDJQsEeK5uMirIKyTLO2bV5Ku6~7pJl_3QOmDkJoSzDcAdCAC8J5WRG_fpqrU7crOEq0~_5oqbgJIuVFWkbuUPD~lUpzSweEa",
    }
    payload = {
        "app_id": 100067,
        "login_id": f"{Id}",
        "app_server_id": 0,
    }
    response = requests.post(url, headers=headers, json=payload, timeout=5)
    try:
        if response.status_code == 200:
            return response.json()['nickname']
        else:
            return "ERROR"
    except:
        return "Name unknown??"


class Proxy:
    def __init__(self, callback_log=None):
        self.username = "bot"
        self.password = "bot"
        self.callback_log = callback_log
        self.server_socket = None
        self.running = False
        self.EncryptedPlayerid = ""
        self.client0500 = None
        self.remote0500 = None
        self.client1200 = None

    def log(self, msg):
        if self.callback_log:
            try:
                self.callback_log(msg)
            except:
                pass

    def fake_friend(self, client, id_str):
        if len(id_str) == 8:
            packet = "060000007708d4d7faba1d100620022a6b08cec2f1051a1b5b3030464630305d2b2b20202020434f4445585b3030464630305d32024d454049b00101b801e807d801d4d8d0ad03e001b2dd8dae03ea011eefbca8efbca5efbcb2efbcafefbcb3efbca8efbca9efbcadefbca1efa3bf8002fd98a8dd03900201d00201"
            packet = re.sub(r'cec2f105', id_str, packet)
            client.send(bytes.fromhex(packet))
        elif len(id_str) == 10:
            packet = "060000006f08d4d7faba1d100620022a6308fb9db9ae061a1c5b3030464630305d2b2be385a4434f44455820205b3030464630305d32024d454040b00113b801e71cd801d4d8d0ad03e00191db8dae03ea010a5a45522d49534b494e47f00101f801911a8002fd98a8dd03900201d0020ad80221"
            packet = re.sub(r'fb9db9ae06', id_str, packet)
            client.send(bytes.fromhex(packet))

    def Encrypt_ID(self, id_str):
        response = requests.get(f'https://besto-api-enc.vercel.app/Enc/{id_str}?Key=Besto-K7J9', timeout=5)
        if response.status_code == 200:
            match = re.search(r"EncryPted Id : (\S+)", response.text)
            if match:
                Enc_Iddd = match.group(1)
                return Enc_Iddd

    def spam_invite(self, dataS, remote):
        global spam_inv
        while spam_inv:
            try:
                for _ in range(5):
                    remote.send(dataS)
                    time.sleep(0.03)
                time.sleep(2.1)
            except:
                pass

    def Msg_Help_En(self):
        try:
            help_msg = "[b][i][c][00FFFF]=== SKINZ BOT COMMANDS ===\n\n"
            help_msg += "[c][FFD700]/help - Show this help\n"
            help_msg += "[c][00FF00]/SPM-RM - Start room spam\n"
            help_msg += "[c][FF0000]@SPM-RM - Stop room spam\n"
            help_msg += "[c][00FF00]/RM-CD - Get room code\n"
            help_msg += "[c][00FF00]/RM-SPY - Spy/AntiKick room\n"
            help_msg += "[c][00FF00]/SPYSQ - Spy squad\n"
            help_msg += "[c][00FF00]/3s - Convert squad to 3\n"
            help_msg += "[c][00FF00]/5s - Convert squad to 5\n"
            help_msg += "[c][00FF00]/6s - Convert squad to 6\n"
            help_msg += "[c][00FF00]/invON - Start invite spam\n"
            help_msg += "[c][FF0000]@invOFF - Stop invite spam\n"
            help_msg += "[c][00FF00]/FOX-YT - Add 51 YT\n"
            help_msg += "[c][00FF00]/GD - Add 1.5M Gold + 16K Diamond\n"
            help_msg += "[c][00FF00]/GOLD - Add 50K Gold\n"
            help_msg += "[c][00FF00]/DIAM - Add 10K Diamond\n"
            help_msg += "[c][00FF00]/add {id} - Add fake friend\n"
            help_msg += "[c][00FF00]/region+{id} - Get player info\n"
            help_msg += "[c][7cfc00]\nSkINz BoT | By @skinz_king"
            send_msg(self.client1200, "1200000147" + "0" * 10 + "10" + "0" * 20, help_msg, 0.2)
        except:
            pass

    def handle_client(self, connection):
        global spam_room, spam_inv, get_room_code, packet_start, recode_packet
        try:
            version, nmethods = connection.recv(2)
            methods = self.get_available_methods(nmethods, connection)
            if 2 not in set(methods):
                connection.close()
                return
            connection.sendall(bytes([SOCKS_VERSION, 2]))
            if not self.verify_credentials(connection):
                return
            version, cmd, _, address_type = connection.recv(4)
            if address_type == 1:
                address = socket.inet_ntoa(connection.recv(4))
            elif address_type == 3:
                domain_length = connection.recv(1)[0]
                address = connection.recv(domain_length)
                address = socket.gethostbyname(address)
            port = int.from_bytes(connection.recv(2), 'big', signed=False)
            try:
                if cmd == 1:
                    remote = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    remote.connect((address, port))
                    bind_address = remote.getsockname()
                else:
                    connection.close()
                    return
                addr = int.from_bytes(socket.inet_aton(bind_address[0]), 'big', signed=False)
                port = bind_address[1]
                reply = b''.join([
                    SOCKS_VERSION.to_bytes(1, 'big'),
                    int(0).to_bytes(1, 'big'),
                    int(0).to_bytes(1, 'big'),
                    int(1).to_bytes(1, 'big'),
                    addr.to_bytes(4, 'big'),
                    port.to_bytes(2, 'big')
                ])
            except Exception as e:
                reply = self.generate_failed_reply(address_type, 5)
            connection.sendall(reply)
            if reply[1] == 0 and cmd == 1:
                self.exchange_loop(connection, remote)
            connection.close()
        except Exception as e:
            self.log(f"Client error: {e}")
            try:
                connection.close()
            except:
                pass

    def squad_rom_invisible(self):
        try:
            packet_invisible = "0503000001d01fb578313150905babcef51dd24ed75fd0a24b024bd1429646114bc22e604afd35a96fbc48710b2d9cfec4378287ec829e33a78608fd2dd138d4d24a19c00fbfdc9f15c77ff86d638b34de95bd886e3075e82d3f4a3888f9b6943463022c43fb90e229f0eaf8a788f6f766d891d99eb2c37b277144923212810b3c80d1c521790154ed270f5241adc136f2a22816e0bc84fcaf79386b27559de966aa788c184d35bbbfaa03a5f08746f8db0e73b2c91ec4515d61f689a0cad30a7cbd6c325151e879dabc43d506b3240abe41bc0d6b4416c18f68ef4af2d04c381be6bf586f6b25727c0c85c03a579137e4a6c602ef6d833dabdab3eba3a5266e5a4731fbfb1720b60f124cd8fd4fa26cc7a9fb6e0a218d8809f57b204d22fa97520aeb99007c7b71c709e53ecc688c9963e0786909152fa93f06dc93085468dae34e1609f33f7dee228fb058c6efd6846b50ac54db0aebb8f5bc2f6751f9e2886dbab41cbaf5a1d8cd88e6c13a2a2a56b613a2d32179dc3f781493a5027322ac0cb1a2d3c79d49fb12ed26230e1561df43d315a27be17b5debdba757803305252b5443f3d77cd319dde9c49a72c636d93d02bdd9597168f378aa6e41d0fd545abf8bc0883f3dac11ea27166683c7111a0f329bf6b6a5"
            self.client0500.send(bytes.fromhex(packet_invisible))
        except:
            pass

    def gen_squad_6(self):
        try:
            pid = self.EncryptedPlayerid
            packet_6 = f'050000032708{pid}100520082a9a0608dbdcd7cb251a910608{pid}12024d4518012005329d0508{pid}121ee28094cd9ecd9fcd9ee29885efbcb6efbca5efbcaeefbcafefbcade385a41a024d4520ebdd88b90628363087cbd1303832421880c38566949be061e1cea561b793e66080a89763e5bfce64480150d60158991468b7db8dae037a05ab93c5b00382011f08d1daf1eb0412054f75656973180420d487d4f0042a0808cc9d85f304100392010b0107090a0b12191a1e20229801db01a0014fc00101d001ada48aaf03e80101880203920208c205d628ae2db202aa02050801109c44aa0208080210ea3018c413aa0208080f10d836188827aa0205081710bd33aa0205082b10e432aa0205083910a070aa0205083d10c16faa02050849108439aa0205081810d836aa0205081a10d836aa0205081c10d836aa0205082010d836aa0205082210d836aa0205082110d836aa0205082310d836aa0205083110e432aa0205084110d836aa0205084d10e432aa0205081b10d836aa0205083410d836aa0205082810e432aa0205082910e432c202cd0112041a0201041a730848121301040506070203f1a802f4a802f2a802f3a8021a0b080110031886032086ac021a0b0802100418810420c59a081a0b0803100418da0620ecb4051a06080520f5ec021a0d08f1a802100318b80320def0041a0d08f2a802100318bc0520d0e90a1a0d08f3a802100318ef032092c9051a1208501201631a0b0863100e188f0420eeba0d1a1b0851120265661a09086520a6910128e7021a08086620822d289e05221f121d65ed0e890ed9049103f503ad02f90abd05e907a1068507cd08950ab109d802a6a38daf03ea020410011801f202080885cab5ee01105c8a0300920300980398e0b3af0ba20319efbca334e385a4eaa884e385a4efbcb4efbca5efbca1efbcada80368b00301c2030a081c100f180320052801e203014fea03003a011a403e50056801721e313733303239333438313635343436323834305f6c646a72387477723378880180909beaf3d18fd919a20100b001e201ea010449444331fa011e313733303239333438313635343436363239355f6f747735637831756c6d'
            self.client0500.send(bytes.fromhex(packet_6))
        except:
            pass

    def gen_squad_3(self):
        try:
            pid = self.EncryptedPlayerid
            packet_3 = f"050000030908{pid}1005203a2afc0508{pid}12024d451801200232880508{pid}1215d8a3d8add881d985d8af4dcda23134e2bc83e29cbf1a024d452093e6c7be0628343084cbd1304218c59be061cc91e6608b9dd164c197a361c8bcce6480c38566480150b60258ed0f6096d9d0ad0368f28390ae037a05acd5cab00382012808f6daf1eb04120ed8b9d980d985d8a7d986d980d98a180720b888d4f0042a0808d19d85f30410039201090107090a0b12191a209801db01a0015aa801d9aff8b103ba010a08b985fe902310011864c00101e80101880208920208b930ea079215b810aa020a080110e43218807d2001aa02050802109035aa020a080f10e43218807d2001aa0205081710be4eaa0205081810b83caa0205081c108139aa0205082010a539aa0205082110e83caa0205082210c63baa0205082b10de3aaa0205083110f02eaa0205083910e052aa02050849109633aa0205081a10e432aa0205082310e432aa0205083d10e432aa0205084110e432aa0205084d10e432aa0205081b10e432aa0205083410e432aa0205082810c03eaa0205082910e432c2022712031a01011a0f0848120b0104050607f1a802f4a8021a0508501201631a060851120265662200d802a8a38daf03ea020410011801f202080883cab5ee01101b8a03009203009803b198b0b10ba20324efbca7efbca8efbcafefbcb3efbcb4e385a4efbcb4efbca5efbca1efbcade385a4e1b6abc2030a082c1001180320012801c2030a081e100f180320092801ca030a080210eec9d3be061801ca030a080410ba83d3be061805ca030a080510ddb1cdbe061801ca030a080610eec9d3be061801ca030a080b10df9ccdbe061807e203024f52ea0300f20300800464900402aa040408011001aa040408011003aa0411080f1d87b1da3f25e8e7673e2d7683293f3a011a403e50056801721e313734313831323439373339303930373138355f6b663530687473786e638801829080dae083f9ae1aa20100b001e301ea010449444331fa011e313734313831323439373339303931303033375f6b7865696d7a7a72726c"
            self.client0500.send(bytes.fromhex(packet_3))
        except:
            pass

    def gen_squad_5(self):
        try:
            pid = self.EncryptedPlayerid
            packet_5 = f"05000001ff08{pid}1005203a2af20308{pid}12024d451801200432f70208{pid}1209424c52585f4d6f642b1a024d4520d78aa5b40628023085cbd1303832421880c38566fa96e660c19de061d998a36180a89763aab9ce64480150c90158e80792010801090a12191a1e209801c901c00101e801018802039202029603aa0208080110e43218807daa0207080f10e4322001aa0205080210e432aa0205081810e432aa0205081a10e432aa0205081c10e432aa0205082010e432aa0205082210e432aa0205082110e432aa0205081710e432aa0205082310e432aa0205082b10e432aa0205083110e432aa0205083910e432aa0205083d10e432aa0205084110e432aa0205084910e432aa0205084d10e432aa0205081b10e432aa0205083410e432aa0205082810e432aa0205082910e432c2022812041a0201041a0508501201631a060851120265661a0f0848120b0104050607f1a802f4a8022200ea0204100118018a03009203009803b7919db30ba20319c2b27854e19687e197a95fe191ade192aae197a95945e19687e20301523a011a403e50056801721e313732303237323231313638373535353930315f736f3278687a61366e347801820103303b30880180e0aecdacceba8e19a20100b00114ea010449444332fa011e313732303237323231313638373535383330335f71356f79736b3934716d"
            self.client0500.send(bytes.fromhex(packet_5))
        except:
            pass

    def adding_1mG_16kD(self):
        try:
            packet_1m_16k_GD = "080000001608edaae28710100820022a0a08bfda5b10fe7d18c801"
            self.client0500.send(bytes.fromhex(packet_1m_16k_GD))
        except:
            pass

    def adding_gold(self):
        try:
            packet_gold = f"080000001308{self.EncryptedPlayerid}100820022a0708a6b10318fa01"
            self.client0500.send(bytes.fromhex(packet_gold))
        except:
            pass

    def adding_daimond(self):
        try:
            packet_diamond = f"080000001608edaae28710100820022a0a08e7be0110b24f18c801"
            self.client0500.send(bytes.fromhex(packet_diamond))
        except:
            pass

    def exchange_loop(self, client, remote):
        global spam_room, spam_inv, get_room_code, packet_start, recode_packet
        while self.running:
            try:
                r, w, e = select.select([client, remote], [], [], 1)
            except:
                break
            if not self.running:
                break
            if client in r:
                try:
                    dataC = client.recv(9999)
                    if not dataC:
                        break
                    if recode_packet and "0515" in dataC.hex()[:4] and len(dataC.hex()) == 140:
                        packet_start = dataC.hex()
                        recode_packet = False
                except:
                    break
                if spam_room and '0e15' in dataC.hex()[0:4]:
                    try:
                        while True:
                            for _ in range(10000):
                                for __ in range(1000):
                                    remote.send(dataC)
                                    time.sleep(0.2)
                            time.sleep(0.01)
                        time.sleep(5)
                    except:
                        pass
                if spam_inv and '0515' in dataC.hex()[0:4]:
                    try:
                        while True:
                            for _ in range(10000):
                                for __ in range(100):
                                    remote.send(dataC)
                                    time.sleep(0.005)
                            time.sleep(0.03)
                        time.sleep(5)
                    except:
                        pass
                if "39699" in str(client):
                    self.client0500 = client
                if "39699" in str(remote):
                    self.remote0500 = remote
                try:
                    if remote.send(dataC) <= 0:
                        break
                except:
                    break
            if remote in r:
                try:
                    dataS = remote.recv(9999)
                    if not dataS:
                        break
                except:
                    break
                self.EncryptedPlayerid = dataS.hex()[12:22]
                self.client1200 = client
                if b"/help" in dataS:
                    threading.Thread(target=self.Msg_Help_En).start()
                if b"/SPM-RM" in dataS:
                    try:
                        spam_room = True
                    except:
                        pass
                if b"@SPM-RM" in dataS:
                    try:
                        spam_room = False
                    except:
                        pass
                if b"/RM-CD" in dataS:
                    try:
                        threading.Thread(target=send_msg, args=(self.client1200, dataS.hex(), f"[b][i][c][7cfc00] - Code Room : {get_room_code}\n By : SkINz BoT!!", 0.001)).start()
                    except:
                        pass
                if b"/RM-SPY" in dataS:
                    try:
                        threading.Thread(target=self.squad_rom_invisible).start()
                        threading.Thread(target=send_msg, args=(self.client1200, dataS.hex(), "[b][i][c][7cfc00] - Spy | AntiKick On", 0.2)).start()
                    except:
                        pass
                if b"/invON" in dataS:
                    try:
                        spam_inv = True
                    except:
                        pass
                if b"@invOFF" in dataS:
                    try:
                        spam_inv = False
                    except:
                        pass
                if b"/SPYSQ" in dataS:
                    try:
                        threading.Thread(target=self.squad_rom_invisible).start()
                        threading.Thread(target=send_msg, args=(self.client1200, dataS.hex(), "[b][i][c][7cfc00] - Spy | AntiKick On", 0.2)).start()
                    except:
                        pass
                if b"/3s" in dataS:
                    try:
                        threading.Thread(target=self.gen_squad_3).start()
                    except:
                        pass
                if b"/5s" in dataS:
                    try:
                        threading.Thread(target=self.gen_squad_5).start()
                    except:
                        pass
                if b"/6s" in dataS:
                    try:
                        threading.Thread(target=self.gen_squad_6).start()
                    except:
                        pass
                if b"/FOX-YT" in dataS:
                    try:
                        threading.Thread(target=self.adding_youtoubrs).start()
                    except:
                        pass
                if b"/GD" in dataS:
                    try:
                        threading.Thread(target=self.adding_1mG_16kD).start()
                    except:
                        pass
                if b"/GOLD" in dataS:
                    try:
                        threading.Thread(target=self.adding_gold).start()
                    except:
                        pass
                if b"/DIAM" in dataS:
                    try:
                        threading.Thread(target=self.adding_daimond).start()
                    except:
                        pass
                if b"/record" in dataS:
                    recode_packet = True
                if b"/start" in dataS:
                    try:
                        self.remote0500.send(bytes.fromhex(packet_start))
                    except:
                        pass
                if '1200' in dataS.hex()[0:4] and b'/add' in dataS:
                    try:
                        i = re.split('/add', str(dataS))[1]
                        if '***' in i:
                            i = i.replace('***', '106')
                        iddd = str(i).split('(\\x')[0]
                        id_val = self.Encrypt_ID(iddd)
                        if id_val:
                            self.fake_friend(self.client0500, id_val)
                    except:
                        pass
                if b'/spm' in dataS:
                    spam_chat = dataC
                    try:
                        for i in range(1):
                            for _ in range(5):
                                remote.send(spam_chat)
                                time.sleep(0.04)
                                time.sleep(0.2)
                        threading.Thread(target=send_msg, args=(self.client1200, dataS.hex(), "[B][C][FF0000] - Spam message Done ", 0.2)).start()
                    except:
                        pass
                if b"/region+" in dataS:
                    try:
                        parts = dataS.split(b"/region+")
                        user_id = parts[1].split(b"\x28")[0].decode("utf-8")
                        bb = get_status(user_id)
                        if "error" not in bb:
                            threading.Thread(target=send_msg, args=(client, dataS.hex(), bb, 0.2)).start()
                        b_info = get_player_info(user_id)
                        if "error" not in b_info:
                            reg = b_info["region"]
                            nick = b_info["nickname"]
                            threading.Thread(target=send_msg, args=(client, dataS.hex(), reg, 0.2)).start()
                            threading.Thread(target=send_msg, args=(client, dataS.hex(), nick, 0.2)).start()
                    except:
                        pass
                if b"/ds" in dataS or b"/emotes" in dataS:
                    try:
                        threading.Thread(target=send_msg, args=(self.client1200, dataS.hex(), "[b][i][c][7cfc00] Emotes feature updated.", 0.2)).start()
                    except:
                        pass
                try:
                    if client.send(dataS) <= 0:
                        pass
                except:
                    pass

    def adding_youtoubrs(self):
        try:
            yout_packets = [
                b"\x06\x00\x00\x00{\x08\xd4\xd7\xfa\xba\x1d\x10\x06 \x02*o\x08\x81\x80\x83\xb6\x01\x1a)[f50057]\xd8\xb5\xd8\xa7\xd8\xa6\xd8\xaf\xe3\x85\xa4\xd8\xa7\xd9\x84\xd8\xa8\xd9\x87\xd8\xa7\xd8\xa6\xd9\x85[f50057]2\x02ME@N\xb0\x01\x13\xb8\x01\xdc)\xd8\x01\xd4\xd8\xd0\xad\x03\xe0\x01\xb2\xdd\x8d\xae\x03\xea\x01\tAO'-'TEAM\xf0\x01\x01\xf8\x01\xdc\x03\x80\x02\xfd\x98\xa8\xdd\x03\x90\x02\x01\xd0\x02\x11\xd8\x02F",
            ]
            for pkt in yout_packets:
                try:
                    self.client0500.send(pkt)
                    time.sleep(0.05)
                except:
                    pass
        except:
            pass

    def generate_failed_reply(self, address_type, error_number):
        return b''.join([
            SOCKS_VERSION.to_bytes(1, 'big'),
            error_number.to_bytes(1, 'big'),
            int(0).to_bytes(1, 'big'),
            address_type.to_bytes(1, 'big'),
            int(0).to_bytes(4, 'big'),
            int(0).to_bytes(4, 'big')
        ])

    def verify_credentials(self, connection):
        try:
            version = connection.recv(1)[0]
            username_len = connection.recv(1)[0]
            username = connection.recv(username_len).decode('utf-8')
            password_len = connection.recv(1)[0]
            password = connection.recv(password_len).decode('utf-8')
            response = bytes([version, 0])
            connection.sendall(response)
            return True
        except:
            return False

    def get_available_methods(self, nmethods, connection):
        methods = []
        for _ in range(nmethods):
            methods.append(connection.recv(1)[0])
        return methods

    def run_proxy(self, ip="127.0.0.1", port=3000):
        self.running = True
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server_socket.bind((ip, port))
        self.server_socket.listen(100)
        self.server_socket.settimeout(1)
        self.log(f"Proxy running on {ip}:{port}")
        while self.running:
            try:
                conn, addr = self.server_socket.accept()
                t = threading.Thread(target=self.handle_client, args=(conn,), daemon=True)
                t.start()
            except socket.timeout:
                continue
            except:
                break
        try:
            self.server_socket.close()
        except:
            pass
        self.log("Proxy stopped")

    def stop_proxy(self):
        self.running = False
        try:
            if self.server_socket:
                self.server_socket.close()
        except:
            pass
