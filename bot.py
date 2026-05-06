import discord
from discord import app_commands
from discord.ext import commands
import os
import json
import time

TOKEN = os.environ.get("DISCORD_TOKEN")
OWNER_ID = int(os.environ.get("OWNER_ID", "0"))
LTC_ADDRESS = "LUdrxLYxb3JuBaWZFF2BS2mA3PizkG6hhS"

SHOP_DATA: dict[str, list[dict]] = {
    "🧑‍💻 Comptes": [
        {"name": "📈 Instagram +1000 Abonnés", "price": 6.00},
        {"name": "🎵 TikTok +1000 Abonnés", "price": 0.0},
        {"name": "🎮 Compte Twitch", "price": 0.0},
        {"name": "🎲 Roblox FA — 1 000 à 2 500 Robux", "price": 5.00},
        {"name": "🎲 Roblox FA — 2 500 à 5 000 Robux", "price": 7.00},
        {"name": "🎲 Roblox FA — 5 000 à 10 000 Robux", "price": 11.00},
        {"name": "🎲 Roblox FA — 10 000 à 15 000 Robux", "price": 15.00},
        {"name": "🎲 Roblox FA — 15 000 à 30 000 Robux", "price": 17.00},
        {"name": "🎲 Roblox FA — 50 000 Robux", "price": 37.00},
    ],
    "📺 Streaming": [
        {"name": "🎬 Netflix", "price": 1.00},
        {"name": "🏰 Disney+", "price": 1.00},
        {"name": "📡 Plex-TV", "price": 0.70},
        {"name": "🎥 Pure-Flix", "price": 0.70},
        {"name": "🍥 Crunchyroll", "price": 0.70},
        {"name": "🏀 NBA", "price": 1.00},
        {"name": "⚽ DAZN", "price": 1.00},
        {"name": "🎞️ Filmora", "price": 1.00},
        {"name": "📺 HBOMax", "price": 0.70},
        {"name": "▶️ YouTube Premium", "price": 3.00},
        {"name": "🎵 Spotify Lifetime Key", "price": 5.00},
        {"name": "📦 Prime Video", "price": 2.00},
        {"name": "🥊 UFC", "price": 1.00},
        {"name": "🎬 CDA", "price": 0.50},
        {"name": "📺 Polsat-Go-Box", "price": 0.50},
        {"name": "🎭 Paramount", "price": 1.00},
        {"name": "📺 TOD-TV", "price": 0.50},
    ],
    "🎮 Steam": [
        {"name": "🔫 Among Us", "price": 1.00},
        {"name": "🪖 Arma 3", "price": 1.20},
        {"name": "🏎️ Assetto Corsa", "price": 1.10},
        {"name": "🚗 BeamNG.drive", "price": 2.00},
        {"name": "🎈 Bloons TD 6", "price": 1.50},
        {"name": "🏗️ Builder Simulator", "price": 1.50},
        {"name": "🚘 Car Dealer Simulator", "price": 1.50},
        {"name": "🚙 Car For Sale Simulator 2", "price": 1.50},
        {"name": "🏚️ Construction Simulator 2", "price": 1.50},
        {"name": "🌆 Cyberpunk 2077", "price": 1.80},
        {"name": "🚛 Euro Truck Simulator 2", "price": 1.20},
        {"name": "🌾 Farming Simulator 2022", "price": 2.00},
        {"name": "⚽ FC 25", "price": 1.50},
        {"name": "🏎️ Forza Horizon 5", "price": 1.50},
        {"name": "🌴 GTA 5", "price": 2.00},
        {"name": "📩 Demande personnalisée", "price": 0.00},
    ],
    "⚡ Fortnite FA": [
        {"name": "🪓 Fortnite Leviathan Axe — 100-200 Skins", "price": 18.00},
        {"name": "🪓 Fortnite Minty Axe — 100-250 Skins", "price": 21.00},
        {"name": "💀 Fortnite The Reaper — 100-250 Skins", "price": 20.00},
        {"name": "🎤 Fortnite Travis Scott — 100-250 Skins", "price": 37.00},
        {"name": "⚔️ Fortnite Black Knight — 60-200 Skins", "price": 74.00},
        {"name": "💃 Fortnite Take The L — 100-250 Skins", "price": 21.00},
        {"name": "👑 Fortnite — 400-550 Skins", "price": 50.00},
        {"name": "🌟 Fortnite — 250-400 Skins", "price": 23.00},
        {"name": "💎 Fortnite — 150-250 Skins", "price": 17.00},
        {"name": "🔥 Fortnite — 100-150 Skins", "price": 9.50},
        {"name": "🎯 Fortnite — 50-100 Skins", "price": 7.50},
        {"name": "🎮 Fortnite — 20-50 Skins", "price": 4.50},
        {"name": "🎮 Fortnite — 10-20 Skins", "price": 1.40},
        {"name": "🎮 Fortnite — 2-10 Skins", "price": 0.70},
        {"name": "💰 Fortnite V-Bucks — 2500-5000", "price": 16.00},
        {"name": "💰 Fortnite V-Bucks — 1000-2500", "price": 7.00},
    ],
    "🔒 VPN": [
        {"name": "🛡️ IP-Vanish", "price": 1.00},
        {"name": "🔐 Nord-VPN", "price": 3.00},
        {"name": "⚛️ Proton VPN", "price": 3.00},
    ],
    "🚗 FiveM": [
        {"name": "🛠️ FiveM Softwares", "price": 0.50},
        {"name": "♨️ Fresh Steam", "price": 0.50},
        {"name": "✅ FiveM Ready", "price": 0.50},
    ],
    "🤖 Intelligence Artificielle": [
        {"name": "🤖 ChatGPT", "price": 3.00},
        {"name": "✨ Gemini", "price": 5.00},
    ],
    "🌐 Autres": [
        {"name": "🎰 Stake", "price": 1.00},
        {"name": "🦉 Duolingo", "price": 0.50},
        {"name": "🛍️ LetyShop", "price": 1.50},
        {"name": "✂️ CapCut", "price": 0.0},
        {"name": "💬 Discord — Compte Aged", "price": 0.0},
    ],
}

CATEGORY_COLORS = {
    "🧑‍💻 Comptes":                  discord.Color.from_rgb(88, 101, 242),
    "📺 Streaming":                    discord.Color.from_rgb(229, 57, 53),
    "🎮 Steam":                        discord.Color.from_rgb(27, 40, 56),
    "⚡ Fortnite FA":                  discord.Color.from_rgb(100, 65, 165),
    "🔒 VPN":                          discord.Color.from_rgb(67, 160, 71),
    "🚗 FiveM":                        discord.Color.from_rgb(255, 152, 0),
    "🤖 Intelligence Artificielle":    discord.Color.from_rgb(0, 188, 212),
    "🌐 Autres":                       discord.Color.from_rgb(142, 36, 170),
}

CATEGORY_BANNERS = {
    "🧑‍💻 Comptes":                "https://i.imgur.com/XmVhVj4.png",
    "📺 Streaming":                 "https://i.imgur.com/Jn7ZGEW.png",
    "🎮 Steam":                     "https://i.imgur.com/6jyRW3l.png",
    "⚡ Fortnite FA":               "https://i.imgur.com/7QbMk1v.png",
}

CART_FILE = "carts.json"
ORDERS_FILE = "orders.json"


def load_json(path: str) -> dict:
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    return {}


def save_json(path: str, data: dict):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)


carts: dict[str, list[dict]] = load_json(CART_FILE)
orders: dict[str, dict] = load_json(ORDERS_FILE)

intents = discord.Intents.default()
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

WARNS_FILE = "warns.json"
warns: dict[str, list[dict]] = load_json(WARNS_FILE) if os.path.exists(WARNS_FILE) else {}


def item_label(item: dict) -> str:
    price_str = f" • {item['price']:.2f}$" if item["price"] > 0 else " • Sur demande"
    return f"{item['name']}{price_str}"


def make_shop_home_embed() -> discord.Embed:
    cats = list(SHOP_DATA.keys())
    embed = discord.Embed(
        title="🏪  Bienvenue dans le Shop",
        description=(
            "> Parcourez nos articles et payez en **Litecoin (LTC)**.\n"
            "> Sélectionnez une catégorie dans le menu ci-dessous.\n\u200b"
        ),
        color=discord.Color.from_rgb(88, 101, 242),
    )
    chunk = [f"{c}" for c in cats]
    embed.add_field(name="📂 Catégories disponibles", value="\n".join(chunk), inline=False)
    embed.set_footer(text="🔒 Visible uniquement par vous  •  💳 Paiement en Litecoin (LTC)")
    return embed


def cart_embed(items: list[dict], user: discord.User | discord.Member) -> discord.Embed:
    total = sum(i["price"] for i in items)
    lines = []
    for item in items:
        price_str = f"`{item['price']:.2f}$`" if item["price"] > 0 else "`Sur demande`"
        lines.append(f"╰ {item['name']} — {price_str}")
    embed = discord.Embed(
        title="🛒  Votre Panier",
        description="\n".join(lines) if lines else "*Votre panier est vide*",
        color=discord.Color.from_rgb(88, 101, 242),
    )
    embed.add_field(name="💰 Total", value=f"**{total:.2f}$**", inline=True)
    embed.add_field(name="📦 Articles", value=f"**{len(items)}**", inline=True)
    embed.add_field(name="🪙 Paiement", value="Litecoin (LTC)", inline=True)
    embed.set_author(name=f"Panier de {user.display_name}", icon_url=user.display_avatar.url)
    embed.set_footer(text="💳 Cliquez sur Payer pour finaliser votre commande")
    return embed


class CategorySelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(
                label=cat,
                emoji=cat.split()[0],
                description=f"{len(SHOP_DATA[cat])} article(s)"
            )
            for cat in SHOP_DATA.keys()
        ]
        super().__init__(placeholder="📂 Choisissez une catégorie...", min_values=1, max_values=1, options=options)

    async def callback(self, interaction: discord.Interaction):
        category = self.values[0]
        items = SHOP_DATA.get(category, [])
        color = CATEGORY_COLORS.get(category, discord.Color.blurple())
        view = ItemView(category, items, interaction.user.id)
        lines = []
        for item in items:
            price_str = f"`{item['price']:.2f}$`" if item["price"] > 0 else "`Sur demande`"
            lines.append(f"╰ {item['name']} — {price_str}")
        embed = discord.Embed(
            title=f"{category}",
            description="\n".join(lines),
            color=color,
        )
        embed.set_footer(text="✅ Cliquez sur un article pour l'ajouter  •  ⬅️ Retour pour changer de catégorie")
        await interaction.response.edit_message(embed=embed, view=view)


class ShopView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=180)
        self.add_item(CategorySelect())


class AddToCartButton(discord.ui.Button):
    def __init__(self, item: dict, user_id: int):
        label = item_label(item)[:80]
        super().__init__(label=label, style=discord.ButtonStyle.success)
        self.item = item
        self.user_id = user_id

    async def callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.user_id:
            await interaction.response.send_message("❌ Ce shop n'est pas le vôtre.", ephemeral=True)
            return
        uid = str(interaction.user.id)
        if uid not in carts:
            carts[uid] = []
        if self.item["name"] not in [c["name"] for c in carts[uid]]:
            carts[uid].append(self.item)
            save_json(CART_FILE, carts)
            price_str = f" — `{self.item['price']:.2f}$`" if self.item["price"] > 0 else ""
            await interaction.response.send_message(
                f"✅ **{self.item['name']}**{price_str} ajouté au panier !", ephemeral=True
            )
        else:
            await interaction.response.send_message(
                f"⚠️ **{self.item['name']}** est déjà dans votre panier.", ephemeral=True
            )


class BackButton(discord.ui.Button):
    def __init__(self, user_id: int):
        super().__init__(label="⬅️ Retour", style=discord.ButtonStyle.secondary, row=4)
        self.user_id = user_id

    async def callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.user_id:
            await interaction.response.send_message("❌ Ce shop n'est pas le vôtre.", ephemeral=True)
            return
        view = ShopView()
        await interaction.response.edit_message(embed=make_shop_home_embed(), view=view)


class ViewCartButton(discord.ui.Button):
    def __init__(self, user_id: int):
        super().__init__(label="🛒 Mon panier", style=discord.ButtonStyle.primary, row=4)
        self.user_id = user_id

    async def callback(self, interaction: discord.Interaction):
        uid = str(interaction.user.id)
        items = carts.get(uid, [])
        if not items:
            await interaction.response.send_message("🛒 Votre panier est vide.", ephemeral=True)
            return
        embed = cart_embed(items, interaction.user)
        view = CartActionView(interaction.user.id)
        await interaction.response.send_message(embed=embed, view=view, ephemeral=True)


class ItemView(discord.ui.View):
    def __init__(self, category: str, items: list[dict], user_id: int):
        super().__init__(timeout=180)
        for item in items[:18]:
            self.add_item(AddToCartButton(item, user_id))
        self.add_item(BackButton(user_id))
        self.add_item(ViewCartButton(user_id))


class CartActionView(discord.ui.View):
    def __init__(self, user_id: int):
        super().__init__(timeout=120)
        self.user_id = user_id

    @discord.ui.button(label="💳 Payer en LTC", style=discord.ButtonStyle.success, emoji="🪙")
    async def pay(self, interaction: discord.Interaction, button: discord.ui.Button):
        if interaction.user.id != self.user_id:
            await interaction.response.send_message("❌ Ce panier n'est pas le vôtre.", ephemeral=True)
            return
        uid = str(interaction.user.id)
        items = carts.get(uid, [])
        if not items:
            await interaction.response.send_message("🛒 Votre panier est vide.", ephemeral=True)
            return
        total = sum(i["price"] for i in items)
        lines = [
            f"╰ {i['name']} — `{i['price']:.2f}$`" if i["price"] > 0 else f"╰ {i['name']} — `Sur demande`"
            for i in items
        ]
        embed = discord.Embed(
            title="🪙  Paiement — Litecoin (LTC)",
            description="\n".join(lines),
            color=discord.Color.from_rgb(215, 188, 0),
        )
        embed.add_field(name="💰 Montant total", value=f"**{total:.2f}$** en LTC", inline=False)
        embed.add_field(name="📬 Adresse LTC", value=f"```{LTC_ADDRESS}```", inline=False)
        embed.add_field(
            name="📋 Instructions",
            value=(
                "**1️⃣** Copiez l'adresse LTC ci-dessus\n"
                "**2️⃣** Envoyez **exactement** le montant indiqué\n"
                "**3️⃣** Cliquez sur **✅ J'ai payé** une fois le virement effectué"
            ),
            inline=False,
        )
        embed.set_footer(text="⚠️ Tout paiement est définitif • La commande sera traitée après vérification")
        view = ConfirmPaymentView(interaction.user.id, items, total)
        await interaction.response.edit_message(embed=embed, view=view)

    @discord.ui.button(label="🗑️ Vider le panier", style=discord.ButtonStyle.danger)
    async def clear(self, interaction: discord.Interaction, button: discord.ui.Button):
        if interaction.user.id != self.user_id:
            await interaction.response.send_message("❌ Ce panier n'est pas le vôtre.", ephemeral=True)
            return
        uid = str(interaction.user.id)
        carts[uid] = []
        save_json(CART_FILE, carts)
        await interaction.response.edit_message(content="🗑️ Votre panier a été vidé.", embed=None, view=None)


class ConfirmPaymentView(discord.ui.View):
    def __init__(self, user_id: int, items: list[dict], total: float):
        super().__init__(timeout=600)
        self.user_id = user_id
        self.items = items
        self.total = total

    @discord.ui.button(label="✅ J'ai payé", style=discord.ButtonStyle.success, emoji="✅")
    async def confirm(self, interaction: discord.Interaction, button: discord.ui.Button):
        if interaction.user.id != self.user_id:
            await interaction.response.send_message("❌ Ce n'est pas votre paiement.", ephemeral=True)
            return
        order_id = f"{interaction.user.id}_{int(interaction.created_at.timestamp())}"
        orders[order_id] = {
            "user_id": str(interaction.user.id),
            "username": str(interaction.user),
            "items": self.items,
            "total": self.total,
            "status": "pending",
        }
        save_json(ORDERS_FILE, orders)
        await interaction.response.edit_message(
            content=(
                "⏳ **Paiement en cours de vérification...**\n\n"
                "Le staff va vérifier votre transaction et vous contactera sous peu par message privé.\n"
                "Merci pour votre achat ! 🙏"
            ),
            embed=None,
            view=None,
        )
        if OWNER_ID:
            try:
                owner = await bot.fetch_user(OWNER_ID)
                lines = [
                    f"╰ {i['name']} — `{i['price']:.2f}$`" if i["price"] > 0 else f"╰ {i['name']} — `Sur demande`"
                    for i in self.items
                ]
                embed = discord.Embed(
                    title="🔔  Nouveau paiement reçu !",
                    color=discord.Color.from_rgb(255, 152, 0),
                )
                embed.add_field(name="👤 Client", value=f"{interaction.user.mention}\n`{interaction.user}`", inline=True)
                embed.add_field(name="💰 Montant", value=f"**{self.total:.2f}$**", inline=True)
                embed.add_field(name="🆔 Order ID", value=f"`{order_id}`", inline=True)
                embed.add_field(name="🛒 Commande", value="\n".join(lines), inline=False)
                embed.add_field(name="🪙 Adresse LTC", value=f"`{LTC_ADDRESS}`", inline=False)
                embed.set_footer(text="Utilisez les boutons ci-dessous pour gérer cette commande")
                view = ReplyToClientView(interaction.user.id, order_id)
                await owner.send(embed=embed, view=view)
            except Exception as e:
                print(f"❌ Impossible d'envoyer DM au owner: {e}")

    @discord.ui.button(label="⬅️ Retour", style=discord.ButtonStyle.secondary)
    async def back(self, interaction: discord.Interaction, button: discord.ui.Button):
        if interaction.user.id != self.user_id:
            await interaction.response.send_message("❌ Ce n'est pas votre session.", ephemeral=True)
            return
        uid = str(interaction.user.id)
        items = carts.get(uid, [])
        embed = cart_embed(items, interaction.user)
        view = CartActionView(interaction.user.id)
        await interaction.response.edit_message(embed=embed, view=view)


class ReplyToClientView(discord.ui.View):
    def __init__(self, client_user_id: int, order_id: str):
        super().__init__(timeout=None)
        self.client_user_id = client_user_id
        self.order_id = order_id

    @discord.ui.button(label="📩 Répondre au client", style=discord.ButtonStyle.primary, emoji="💬")
    async def reply(self, interaction: discord.Interaction, button: discord.ui.Button):
        modal = ReplyModal(self.client_user_id, self.order_id)
        await interaction.response.send_modal(modal)

    @discord.ui.button(label="✅ Valider", style=discord.ButtonStyle.success, emoji="✅")
    async def validate(self, interaction: discord.Interaction, button: discord.ui.Button):
        try:
            client = await bot.fetch_user(self.client_user_id)
            order = orders.get(self.order_id, {})
            lines = [f"╰ {i['name']}" for i in order.get("items", [])]
            embed = discord.Embed(
                title="✅  Commande validée !",
                description="Votre paiement a été confirmé par le staff.\nVoici le récapitulatif de votre commande :",
                color=discord.Color.green(),
            )
            embed.add_field(name="🛒 Articles", value="\n".join(lines) if lines else "N/A", inline=False)
            embed.set_footer(text="Merci pour votre achat ! 🙏 Contactez le staff si besoin.")
            await client.send(embed=embed)
            orders[self.order_id]["status"] = "validated"
            save_json(ORDERS_FILE, orders)
            await interaction.response.edit_message(
                content=f"✅ Commande `{self.order_id}` validée — client notifié par DM.",
                embed=None, view=None,
            )
        except Exception as e:
            await interaction.response.send_message(f"❌ Erreur : {e}", ephemeral=True)

    @discord.ui.button(label="❌ Annuler", style=discord.ButtonStyle.danger, emoji="❌")
    async def cancel(self, interaction: discord.Interaction, button: discord.ui.Button):
        try:
            client = await bot.fetch_user(self.client_user_id)
            embed = discord.Embed(
                title="❌  Commande annulée",
                description="Votre commande n'a pas pu être validée.\nContactez le staff pour plus d'informations.",
                color=discord.Color.red(),
            )
            await client.send(embed=embed)
            if self.order_id in orders:
                orders[self.order_id]["status"] = "cancelled"
                save_json(ORDERS_FILE, orders)
            await interaction.response.edit_message(
                content=f"❌ Commande `{self.order_id}` annulée — client notifié.",
                embed=None, view=None,
            )
        except Exception as e:
            await interaction.response.send_message(f"❌ Erreur : {e}", ephemeral=True)


class ReplyModal(discord.ui.Modal, title="✉️ Envoyer un message au client"):
    message = discord.ui.TextInput(
        label="Votre message",
        style=discord.TextStyle.paragraph,
        placeholder="Écrivez votre message ici...",
        required=True,
        max_length=1000,
    )

    def __init__(self, client_user_id: int, order_id: str):
        super().__init__()
        self.client_user_id = client_user_id
        self.order_id = order_id

    async def on_submit(self, interaction: discord.Interaction):
        try:
            client = await bot.fetch_user(self.client_user_id)
            embed = discord.Embed(
                title="📩  Message du Staff",
                description=self.message.value,
                color=discord.Color.blurple(),
            )
            embed.set_footer(text=f"Concernant votre commande #{self.order_id}")
            await client.send(embed=embed)
            await interaction.response.send_message("✅ Message envoyé au client !", ephemeral=True)
        except Exception as e:
            await interaction.response.send_message(f"❌ Erreur : {e}", ephemeral=True)


@bot.event
async def on_ready():
    import asyncio
    print(f"✅ Bot connecté : {bot.user} (ID: {bot.user.id})")
    print(f"👤 Owner ID : {OWNER_ID}")
    print(f"🏠 Serveurs : {len(bot.guilds)}")
    print("🔄 Synchronisation des commandes en cours...")
    for guild in bot.guilds:
        try:
            bot.tree.copy_global_to(guild=guild)
            synced = await asyncio.wait_for(bot.tree.sync(guild=guild), timeout=30)
            print(f"✅ {len(synced)} commandes synced → {guild.name}")
        except asyncio.TimeoutError:
            print(f"⏰ Timeout sync {guild.name}, retry global...")
            try:
                synced = await bot.tree.sync()
                print(f"✅ {len(synced)} commandes synced (global)")
            except Exception as e2:
                print(f"❌ Erreur global sync: {e2}")
        except Exception as e:
            print(f"⚠️ Erreur sync {guild.name}: {e}")
    print("✅ Synchronisation terminée.")


@bot.tree.command(name="shop", description="🛍️ Ouvrir le shop (visible uniquement par vous)")
async def shop(interaction: discord.Interaction):
    await interaction.response.send_message(embed=make_shop_home_embed(), view=ShopView(), ephemeral=True)


@bot.tree.command(name="panier", description="🛒 Voir votre panier")
async def panier(interaction: discord.Interaction):
    uid = str(interaction.user.id)
    items = carts.get(uid, [])
    if not items:
        await interaction.response.send_message(
            "🛒 Votre panier est vide. Utilisez `/shop` pour ajouter des articles.", ephemeral=True
        )
        return
    embed = cart_embed(items, interaction.user)
    view = CartActionView(interaction.user.id)
    await interaction.response.send_message(embed=embed, view=view, ephemeral=True)


@bot.tree.command(name="ping", description="🏓 Affiche la latence du bot")
async def ping(interaction: discord.Interaction):
    latency = round(bot.latency * 1000)
    embed = discord.Embed(
        title="🏓  Pong !",
        description=f"Latence du bot : **{latency} ms**",
        color=discord.Color.green() if latency < 100 else discord.Color.orange() if latency < 200 else discord.Color.red(),
    )
    await interaction.response.send_message(embed=embed)


@bot.tree.command(name="ban", description="🔨 Bannir un membre du serveur")
@app_commands.describe(user_id="L'ID Discord du membre à bannir", raison="Raison du ban")
@app_commands.checks.has_permissions(ban_members=True)
async def ban(interaction: discord.Interaction, user_id: str, raison: str = "Aucune raison fournie"):
    try:
        user = await bot.fetch_user(int(user_id))
        await interaction.guild.ban(user, reason=raison)
        embed = discord.Embed(
            title="🔨  Membre banni",
            color=discord.Color.red(),
        )
        embed.add_field(name="👤 Utilisateur", value=f"{user} (`{user.id}`)", inline=False)
        embed.add_field(name="📋 Raison", value=raison, inline=False)
        embed.add_field(name="🛡️ Modérateur", value=interaction.user.mention, inline=False)
        await interaction.response.send_message(embed=embed)
    except discord.NotFound:
        await interaction.response.send_message("❌ Utilisateur introuvable.", ephemeral=True)
    except discord.Forbidden:
        await interaction.response.send_message("❌ Je n'ai pas la permission de bannir cet utilisateur.", ephemeral=True)
    except ValueError:
        await interaction.response.send_message("❌ ID invalide. Entrez un ID Discord numérique.", ephemeral=True)


@ban.error
async def ban_error(interaction: discord.Interaction, error: app_commands.AppCommandError):
    if isinstance(error, app_commands.MissingPermissions):
        await interaction.response.send_message("❌ Vous n'avez pas la permission de bannir des membres.", ephemeral=True)


@bot.tree.command(name="lock", description="🔒 Verrouiller / déverrouiller un salon")
@app_commands.checks.has_permissions(manage_channels=True)
async def lock(interaction: discord.Interaction):
    channel = interaction.channel
    everyone = interaction.guild.default_role
    overwrite = channel.overwrites_for(everyone)
    if overwrite.send_messages is False:
        overwrite.send_messages = None
        await channel.set_permissions(everyone, overwrite=overwrite)
        embed = discord.Embed(
            title="🔓  Salon déverrouillé",
            description=f"{channel.mention} est maintenant **ouvert** à tous.",
            color=discord.Color.green(),
        )
    else:
        overwrite.send_messages = False
        await channel.set_permissions(everyone, overwrite=overwrite)
        embed = discord.Embed(
            title="🔒  Salon verrouillé",
            description=f"{channel.mention} est maintenant **verrouillé**. Seuls les modérateurs peuvent écrire.",
            color=discord.Color.red(),
        )
    embed.set_footer(text=f"Action par {interaction.user.display_name}")
    await interaction.response.send_message(embed=embed)


@lock.error
async def lock_error(interaction: discord.Interaction, error: app_commands.AppCommandError):
    if isinstance(error, app_commands.MissingPermissions):
        await interaction.response.send_message("❌ Vous n'avez pas la permission de gérer les salons.", ephemeral=True)


@bot.tree.command(name="dmall", description="📨 Envoyer un message privé à tous les membres (Owner uniquement)")
@app_commands.describe(message="Le message à envoyer à tous les membres")
async def dmall(interaction: discord.Interaction, message: str):
    if interaction.user.id != OWNER_ID:
        await interaction.response.send_message("❌ Vous n'êtes pas autorisé à utiliser cette commande.", ephemeral=True)
        return

    await interaction.response.send_message(
        f"📨 **Envoi en cours...** Je vais DM tous les membres du serveur.", ephemeral=True
    )

    guild = interaction.guild
    success = 0
    failed = 0

    async for member in guild.fetch_members(limit=None):
        if member.bot:
            continue
        try:
            personalized = message.replace("{user}", member.display_name).replace("{mention}", member.mention)
            await member.send(personalized)
            success += 1
        except Exception:
            failed += 1

    report = discord.Embed(
        title="📊  Rapport DM All",
        color=discord.Color.green(),
    )
    report.add_field(name="✅ Envoyés", value=str(success), inline=True)
    report.add_field(name="❌ Échoués", value=str(failed), inline=True)
    report.add_field(name="📝 Message", value=message[:200], inline=False)
    try:
        await interaction.followup.send(embed=report, ephemeral=True)
    except Exception:
        pass


@bot.tree.command(name="warn", description="⚠️ Avertir un membre (3 warns = ban automatique)")
@app_commands.describe(member="Le membre à avertir", raison="Raison de l'avertissement")
@app_commands.checks.has_permissions(moderate_members=True)
async def warn(interaction: discord.Interaction, member: discord.Member, raison: str = "Aucune raison fournie"):
    if member.bot:
        await interaction.response.send_message("❌ Vous ne pouvez pas avertir un bot.", ephemeral=True)
        return
    uid = str(member.id)
    if uid not in warns:
        warns[uid] = []
    warns[uid].append({"raison": raison, "par": str(interaction.user), "guild": str(interaction.guild_id)})
    save_json(WARNS_FILE, warns)
    count = len(warns[uid])

    embed = discord.Embed(
        title="⚠️  Avertissement",
        color=discord.Color.orange(),
    )
    embed.add_field(name="👤 Membre", value=f"{member.mention} (`{member}`)", inline=False)
    embed.add_field(name="📋 Raison", value=raison, inline=False)
    embed.add_field(name="🔢 Total warns", value=f"**{count} / 3**", inline=True)
    embed.add_field(name="🛡️ Modérateur", value=interaction.user.mention, inline=True)

    if count >= 3:
        embed.add_field(name="🔨 Action", value="**Banni automatiquement** (3 warns atteints)", inline=False)
        embed.color = discord.Color.red()
        try:
            await member.send(embed=discord.Embed(
                title="🔨 Vous avez été banni",
                description=f"Vous avez reçu **3 avertissements** sur **{interaction.guild.name}** et avez été banni automatiquement.\nDernier warn : {raison}",
                color=discord.Color.red(),
            ))
        except Exception:
            pass
        await member.ban(reason=f"3 avertissements atteints — dernier : {raison}")
        warns[uid] = []
        save_json(WARNS_FILE, warns)
    else:
        try:
            await member.send(embed=discord.Embed(
                title="⚠️ Avertissement reçu",
                description=f"Vous avez reçu un avertissement sur **{interaction.guild.name}**.\n📋 Raison : {raison}\n🔢 Total : **{count}/3**",
                color=discord.Color.orange(),
            ))
        except Exception:
            pass

    await interaction.response.send_message(embed=embed)


@warn.error
async def warn_error(interaction: discord.Interaction, error: app_commands.AppCommandError):
    if isinstance(error, app_commands.MissingPermissions):
        await interaction.response.send_message("❌ Permission insuffisante.", ephemeral=True)


@bot.tree.command(name="warnings", description="📋 Voir les avertissements d'un membre")
@app_commands.describe(member="Le membre à vérifier")
@app_commands.checks.has_permissions(moderate_members=True)
async def warnings(interaction: discord.Interaction, member: discord.Member):
    uid = str(member.id)
    member_warns = warns.get(uid, [])
    embed = discord.Embed(
        title=f"📋  Avertissements — {member.display_name}",
        color=discord.Color.orange() if member_warns else discord.Color.green(),
    )
    if not member_warns:
        embed.description = "✅ Aucun avertissement."
    else:
        for i, w in enumerate(member_warns, 1):
            embed.add_field(name=f"⚠️ Warn #{i}", value=f"📋 {w['raison']}\n🛡️ Par : {w['par']}", inline=False)
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.set_footer(text=f"{len(member_warns)}/3 avertissements")
    await interaction.response.send_message(embed=embed, ephemeral=True)


@bot.tree.command(name="clearwarns", description="🗑️ Supprimer tous les avertissements d'un membre")
@app_commands.describe(member="Le membre à réinitialiser")
@app_commands.checks.has_permissions(moderate_members=True)
async def clearwarns(interaction: discord.Interaction, member: discord.Member):
    uid = str(member.id)
    count = len(warns.get(uid, []))
    warns[uid] = []
    save_json(WARNS_FILE, warns)
    embed = discord.Embed(
        title="🗑️  Warns effacés",
        description=f"✅ **{count}** avertissement(s) supprimé(s) pour {member.mention}.",
        color=discord.Color.green(),
    )
    embed.set_footer(text=f"Action par {interaction.user.display_name}")
    await interaction.response.send_message(embed=embed)


@bot.tree.command(name="unwarn", description="↩️ Retirer le dernier avertissement d'un membre")
@app_commands.describe(member="Le membre à dé-avertir")
@app_commands.checks.has_permissions(moderate_members=True)
async def unwarn(interaction: discord.Interaction, member: discord.Member):
    uid = str(member.id)
    member_warns = warns.get(uid, [])
    if not member_warns:
        await interaction.response.send_message(f"✅ {member.mention} n'a aucun avertissement.", ephemeral=True)
        return
    removed = member_warns.pop()
    warns[uid] = member_warns
    save_json(WARNS_FILE, warns)
    embed = discord.Embed(
        title="↩️  Avertissement retiré",
        color=discord.Color.green(),
    )
    embed.add_field(name="👤 Membre", value=f"{member.mention} (`{member}`)", inline=False)
    embed.add_field(name="🗑️ Warn retiré", value=removed["raison"], inline=False)
    embed.add_field(name="🔢 Warns restants", value=f"**{len(member_warns)}/3**", inline=True)
    embed.add_field(name="🛡️ Modérateur", value=interaction.user.mention, inline=True)
    await interaction.response.send_message(embed=embed)


@unwarn.error
async def unwarn_error(interaction: discord.Interaction, error: app_commands.AppCommandError):
    if isinstance(error, app_commands.MissingPermissions):
        await interaction.response.send_message("❌ Permission insuffisante.", ephemeral=True)


@bot.tree.command(name="kick", description="👢 Expulser un membre du serveur")
@app_commands.describe(member="Le membre à expulser", raison="Raison de l'expulsion")
@app_commands.checks.has_permissions(kick_members=True)
async def kick(interaction: discord.Interaction, member: discord.Member, raison: str = "Aucune raison fournie"):
    try:
        try:
            await member.send(embed=discord.Embed(
                title="👢 Vous avez été expulsé",
                description=f"Vous avez été expulsé de **{interaction.guild.name}**.\n📋 Raison : {raison}",
                color=discord.Color.orange(),
            ))
        except Exception:
            pass
        await member.kick(reason=raison)
        embed = discord.Embed(title="👢  Membre expulsé", color=discord.Color.orange())
        embed.add_field(name="👤 Membre", value=f"{member} (`{member.id}`)", inline=False)
        embed.add_field(name="📋 Raison", value=raison, inline=False)
        embed.add_field(name="🛡️ Modérateur", value=interaction.user.mention, inline=True)
        await interaction.response.send_message(embed=embed)
    except discord.Forbidden:
        await interaction.response.send_message("❌ Je n'ai pas la permission d'expulser ce membre.", ephemeral=True)


@kick.error
async def kick_error(interaction: discord.Interaction, error: app_commands.AppCommandError):
    if isinstance(error, app_commands.MissingPermissions):
        await interaction.response.send_message("❌ Permission insuffisante.", ephemeral=True)


@bot.tree.command(name="mute", description="🔇 Rendre muet un membre temporairement")
@app_commands.describe(member="Le membre à muter", minutes="Durée en minutes", raison="Raison")
@app_commands.checks.has_permissions(moderate_members=True)
async def mute(interaction: discord.Interaction, member: discord.Member, minutes: int = 10, raison: str = "Aucune raison fournie"):
    import datetime
    if minutes < 1 or minutes > 40320:
        await interaction.response.send_message("❌ La durée doit être entre 1 et 40 320 minutes (28 jours).", ephemeral=True)
        return
    try:
        until = discord.utils.utcnow() + datetime.timedelta(minutes=minutes)
        await member.timeout(until, reason=raison)
        embed = discord.Embed(title="🔇  Membre muté", color=discord.Color.from_rgb(255, 152, 0))
        embed.add_field(name="👤 Membre", value=f"{member.mention} (`{member}`)", inline=False)
        embed.add_field(name="⏱️ Durée", value=f"**{minutes} minute(s)**", inline=True)
        embed.add_field(name="📋 Raison", value=raison, inline=True)
        embed.add_field(name="🛡️ Modérateur", value=interaction.user.mention, inline=False)
        try:
            await member.send(embed=discord.Embed(
                title="🔇 Vous avez été muté",
                description=f"Vous avez été muté sur **{interaction.guild.name}** pendant **{minutes} minute(s)**.\n📋 Raison : {raison}",
                color=discord.Color.orange(),
            ))
        except Exception:
            pass
        await interaction.response.send_message(embed=embed)
    except discord.Forbidden:
        await interaction.response.send_message("❌ Je n'ai pas la permission de muter ce membre.", ephemeral=True)


@mute.error
async def mute_error(interaction: discord.Interaction, error: app_commands.AppCommandError):
    if isinstance(error, app_commands.MissingPermissions):
        await interaction.response.send_message("❌ Permission insuffisante.", ephemeral=True)


@bot.tree.command(name="unmute", description="🔊 Retirer le mute d'un membre")
@app_commands.describe(member="Le membre à unmuter")
@app_commands.checks.has_permissions(moderate_members=True)
async def unmute(interaction: discord.Interaction, member: discord.Member):
    try:
        await member.timeout(None)
        embed = discord.Embed(
            title="🔊  Mute retiré",
            description=f"✅ {member.mention} peut à nouveau écrire.",
            color=discord.Color.green(),
        )
        embed.set_footer(text=f"Action par {interaction.user.display_name}")
        await interaction.response.send_message(embed=embed)
    except discord.Forbidden:
        await interaction.response.send_message("❌ Permission insuffisante.", ephemeral=True)


@bot.tree.command(name="unban", description="✅ Débannir un membre")
@app_commands.describe(user_id="L'ID Discord du membre à débannir")
@app_commands.checks.has_permissions(ban_members=True)
async def unban(interaction: discord.Interaction, user_id: str):
    try:
        user = await bot.fetch_user(int(user_id))
        await interaction.guild.unban(user)
        embed = discord.Embed(
            title="✅  Membre débanni",
            description=f"**{user}** (`{user.id}`) a été débanni.",
            color=discord.Color.green(),
        )
        embed.set_footer(text=f"Action par {interaction.user.display_name}")
        await interaction.response.send_message(embed=embed)
    except discord.NotFound:
        await interaction.response.send_message("❌ Utilisateur introuvable ou pas banni.", ephemeral=True)
    except ValueError:
        await interaction.response.send_message("❌ ID invalide.", ephemeral=True)


@bot.tree.command(name="clear", description="🧹 Supprimer des messages dans le salon")
@app_commands.describe(nombre="Nombre de messages à supprimer (1-100)")
@app_commands.checks.has_permissions(manage_messages=True)
async def clear(interaction: discord.Interaction, nombre: int = 10):
    if nombre < 1 or nombre > 100:
        await interaction.response.send_message("❌ Entre 1 et 100 messages.", ephemeral=True)
        return
    await interaction.response.defer(ephemeral=True)
    deleted = await interaction.channel.purge(limit=nombre)
    embed = discord.Embed(
        title="🧹  Messages supprimés",
        description=f"✅ **{len(deleted)}** message(s) supprimé(s) dans {interaction.channel.mention}.",
        color=discord.Color.green(),
    )
    embed.set_footer(text=f"Action par {interaction.user.display_name}")
    await interaction.followup.send(embed=embed, ephemeral=True)


@clear.error
async def clear_error(interaction: discord.Interaction, error: app_commands.AppCommandError):
    if isinstance(error, app_commands.MissingPermissions):
        await interaction.response.send_message("❌ Permission insuffisante.", ephemeral=True)


@bot.tree.command(name="slowmode", description="🐢 Définir le slowmode d'un salon")
@app_commands.describe(secondes="Délai en secondes (0 = désactivé, max 21600)")
@app_commands.checks.has_permissions(manage_channels=True)
async def slowmode(interaction: discord.Interaction, secondes: int = 0):
    if secondes < 0 or secondes > 21600:
        await interaction.response.send_message("❌ Entre 0 et 21 600 secondes.", ephemeral=True)
        return
    await interaction.channel.edit(slowmode_delay=secondes)
    if secondes == 0:
        embed = discord.Embed(
            title="🐢  Slowmode désactivé",
            description=f"✅ Le slowmode est **désactivé** dans {interaction.channel.mention}.",
            color=discord.Color.green(),
        )
    else:
        embed = discord.Embed(
            title="🐢  Slowmode activé",
            description=f"⏱️ Slowmode de **{secondes}s** activé dans {interaction.channel.mention}.",
            color=discord.Color.orange(),
        )
    embed.set_footer(text=f"Action par {interaction.user.display_name}")
    await interaction.response.send_message(embed=embed)


@bot.tree.command(name="userinfo", description="🔍 Voir les infos d'un membre")
@app_commands.describe(member="Le membre à inspecter")
async def userinfo(interaction: discord.Interaction, member: discord.Member = None):
    member = member or interaction.user
    uid = str(member.id)
    warn_count = len(warns.get(uid, []))
    roles = [r.mention for r in member.roles if r.name != "@everyone"]
    embed = discord.Embed(title=f"🔍  Infos — {member.display_name}", color=member.color)
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.add_field(name="🪪 Pseudo", value=str(member), inline=True)
    embed.add_field(name="🆔 ID", value=f"`{member.id}`", inline=True)
    embed.add_field(name="⚠️ Warns", value=f"**{warn_count}/3**", inline=True)
    embed.add_field(name="📅 Compte créé", value=f"<t:{int(member.created_at.timestamp())}:R>", inline=True)
    embed.add_field(name="📥 A rejoint", value=f"<t:{int(member.joined_at.timestamp())}:R>", inline=True)
    embed.add_field(name="🎭 Rôles", value=" ".join(roles) if roles else "Aucun", inline=False)
    await interaction.response.send_message(embed=embed, ephemeral=True)


@bot.tree.command(name="serverinfo", description="🏠 Voir les infos du serveur")
async def serverinfo(interaction: discord.Interaction):
    guild = interaction.guild
    embed = discord.Embed(title=f"🏠  {guild.name}", color=discord.Color.from_rgb(88, 101, 242))
    if guild.icon:
        embed.set_thumbnail(url=guild.icon.url)
    embed.add_field(name="🆔 ID", value=f"`{guild.id}`", inline=True)
    embed.add_field(name="👑 Propriétaire", value=f"<@{guild.owner_id}>", inline=True)
    embed.add_field(name="👥 Membres", value=f"**{guild.member_count}**", inline=True)
    embed.add_field(name="📝 Salons", value=f"**{len(guild.channels)}**", inline=True)
    embed.add_field(name="🎭 Rôles", value=f"**{len(guild.roles)}**", inline=True)
    embed.add_field(name="😀 Emojis", value=f"**{len(guild.emojis)}**", inline=True)
    embed.add_field(name="📅 Créé", value=f"<t:{int(guild.created_at.timestamp())}:R>", inline=False)
    await interaction.response.send_message(embed=embed)


if __name__ == "__main__":
    if not TOKEN:
        print("❌ DISCORD_TOKEN manquant ! Ajoutez-le dans les secrets.")
    else:
        bot.run(TOKEN)
