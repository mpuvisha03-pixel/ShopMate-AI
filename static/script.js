
let allProducts = [];
let activeCategory = "All";
let cart = JSON.parse(localStorage.getItem("shopmateCart") || "[]");

async function loadProducts() {
    try {
        const response = await fetch("/api/products");

        if (!response.ok) {
            throw new Error("Unable to load products");
        }

        allProducts = await response.json();
        renderProducts(allProducts);
        updateCart();

    } catch (error) {
        document.getElementById("productGrid").textContent =
            "Unable to load products. Please refresh the page.";
    }
}

function renderProducts(items) {
    const grid = document.getElementById("productGrid");
    grid.innerHTML = "";

    if (!items.length) {
        const empty = document.createElement("div");
        empty.className = "empty-state";
        empty.textContent = "No products found. Try another search! 💜";
        grid.appendChild(empty);
        return;
    }

    items.forEach(product => {
        const card = document.createElement("article");
        card.className = "product-card";

        const visual = document.createElement("div");
        visual.className = "product-visual";
        visual.textContent = product.emoji;

        const tag = document.createElement("span");
        tag.className = "product-tag";
        tag.textContent = product.tag;
        visual.appendChild(tag);

        const name = document.createElement("h3");
        name.textContent = product.name;

        const category = document.createElement("p");
        category.className = "category";
        category.textContent = product.category;

        const rating = document.createElement("p");
        rating.className = "rating";
        rating.textContent = "★ " + product.rating + " / 5";

        const price = document.createElement("div");
        price.className = "price";
        price.textContent = "₹" + product.price.toLocaleString("en-IN");

        const oldPrice = document.createElement("span");
        oldPrice.className = "old-price";
        oldPrice.textContent = "₹" + product.old_price.toLocaleString("en-IN");
        price.appendChild(oldPrice);

        const button = document.createElement("button");
        button.className = "add-button";
        button.textContent = "＋ Add to Cart";
        button.addEventListener("click", () => addToCart(product.id));

        card.append(visual, name, category, rating, price, button);
        grid.appendChild(card);
    });
}

function filterCategory(category, clickedButton) {
    activeCategory = category;

    document.querySelectorAll(".filter").forEach(button => {
        button.classList.remove("active");
    });

    if (clickedButton) {
        clickedButton.classList.add("active");
    } else {
        document.querySelectorAll(".filter").forEach(button => {
            if (button.textContent.trim() === category ||
                (category === "All" && button.textContent.trim() === "All Products")) {
                button.classList.add("active");
            }
        });
    }

    searchProducts();
    document.getElementById("products").scrollIntoView({ behavior: "smooth" });
}

function searchProducts() {
    const query = document.getElementById("searchInput").value.toLowerCase();

    const filtered = allProducts.filter(product => {
        const matchesCategory = activeCategory === "All" ||
            product.category === activeCategory;

        const matchesSearch =
            product.name.toLowerCase().includes(query) ||
            product.category.toLowerCase().includes(query) ||
            product.description.toLowerCase().includes(query);

        return matchesCategory && matchesSearch;
    });

    renderProducts(filtered);
}

function addToCart(id) {
    const existing = cart.find(item => item.id === id);

    if (existing) {
        existing.quantity++;
    } else {
        cart.push({ id, quantity: 1 });
    }

    saveCart();
    alert("💜 Product added to your cart!");
}

function saveCart() {
    localStorage.setItem("shopmateCart", JSON.stringify(cart));
    updateCart();
}

function updateCart() {
    const container = document.getElementById("cartItems");
    if (!container) return;

    container.innerHTML = "";

    let total = 0;
    let count = 0;

    cart.forEach(item => {
        const product = allProducts.find(p => p.id === item.id);
        if (!product || item.quantity <= 0) return;

        total += product.price * item.quantity;
        count += item.quantity;

        const row = document.createElement("div");
        row.className = "cart-item";

        const info = document.createElement("div");

        const title = document.createElement("strong");
        title.textContent = product.emoji + " " + product.name;

        const details = document.createElement("small");
        details.textContent = "₹" + product.price + " × " + item.quantity;

        info.append(title, document.createElement("br"), details);

        const remove = document.createElement("button");
        remove.className = "remove-button";
        remove.textContent = "Remove";
        remove.onclick = () => removeFromCart(item.id);

        row.append(info, remove);
        container.appendChild(row);
    });

    if (count === 0) {
        container.textContent =
            "Your cart is empty. Let's find something lovely! 💜";
    }

    document.getElementById("cartCount").textContent = count;

    document.getElementById("cartTotal").textContent =
        "₹" + total.toLocaleString("en-IN");
}

function removeFromCart(id) {
    cart = cart.filter(item => item.id !== id);
    saveCart();
}

function toggleCart() {
    document.getElementById("cartPanel").classList.toggle("open");
    document.getElementById("cartOverlay").classList.toggle("show");
}

function checkout() {
    if (cart.length === 0) {
        alert("Your shopping cart is empty!");
        return;
    }

    alert("🎉 Thank you for exploring ShopMate AI! This is a demo checkout. No actual order or payment has been made.");
}

const chatForm = document.getElementById("chatForm");
const chatInput = document.getElementById("chatInput");
const chatMessages = document.getElementById("chatMessages");

let chatBusy = false;

function addMessage(message, type) {
    const bubble = document.createElement("div");
    bubble.className = "message " + type;
    bubble.textContent = message;

    chatMessages.appendChild(bubble);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    return bubble;
}

async function sendMessage(message) {
    message = message.trim();

    if (!message || chatBusy) return;

    chatBusy = true;

    const submitButton = chatForm.querySelector("button");
    submitButton.disabled = true;

    addMessage(message, "user");
    chatInput.value = "";

    const loading = addMessage("ShopMate is thinking... ✨", "bot");

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.reply || "Chat request failed");
        }

        loading.textContent =
            data.reply || "Sorry, I couldn't generate a response.";

    } catch (error) {
        console.error("Chat error:", error);
        loading.textContent =
            "Sorry! Something went wrong. Please try again.";

    } finally {
        chatBusy = false;
        submitButton.disabled = false;
        chatInput.focus();
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
}

chatForm.addEventListener("submit", function(event) {
    event.preventDefault();
    sendMessage(chatInput.value);
});

function sendQuick(message) {
    sendMessage(message);
}

loadProducts();
