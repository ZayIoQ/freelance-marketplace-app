<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const newItem = ref({
  title: '',
  price: 0,
  price_usdt: 0,
  description: '',
  image_url: ''
});


const showCreateModal = ref(false);

const handleCreateItem = async () => {
    try {
        
        const response = await api.post('http://127.0.0.1:8000/items', newItem.value);
        
        alert("Товар успешно добавлен!");

        
        showCreateModal.value = false;

        
        newItem.value = {
            title: '',
            price: 0,
            price_usdt: 0,
            description: '',
            image_url: ''
        };

        
        await fetchItems(); 

    } catch (error) {
        console.error('Ошибка при создании товара:', error.response?.data || error);
        alert("Ошибка: " + (error.response?.data?.detail || "не удалось создать товар"));
    }
};

const showAuthModal = ref(false); 
const authMode = ref('login'); 

const openAuth = () => {
  showAuthModal.value = true;
};

const isLoggedIn = ref(!!localStorage.getItem('user_token'));
const items = ref([])


const api = axios.create({
  baseURL: 'http://127.0.0.1:8000'
});

api.interceptors.request.use(config => {
  const token = localStorage.getItem('user_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});


const handleAuth = () => {
  if (authMode.value === 'login') {
    handleLogin();
  } else {
    handleRegister();
  }
};
const fetchItems = async () => {
  try {
    const response = await api.get('/items')
    items.value = response.data.items
  } catch (error) {
    console.error("Ошибка загрузки:", error)
  }
}
const authForm = ref({
  username: '',
  password: ''
});

const handleLogin = async () => {
  try {
    const response = await api.post('/login', authForm.value);
    
    
    localStorage.setItem('user_token', response.data.access_token);
    isLoggedIn.value = true;
    showAuthModal.value = false;
    alert("Успешный вход!");
    
  } catch (error) {
    console.error("Детали ошибки:", error.response?.data);
    const message = error.response?.data?.detail || "Ошибка сервера";
    alert("Ошибка входа: " + message);
  }
};




const handleRegister = async () => {
  try {
    const response = await api.post('/register', {
      username: authForm.value.username,
      password: authForm.value.password
    })
    
    alert(response.data.message)
    authMode.value = 'login' 
  } catch (error) {
    
    alert(error.response?.data?.detail || "Ошибка регистрации")
  }
}

const logout = () => {
  localStorage.removeItem('user_token');
  isLoggedIn.value = false;
  window.location.reload(); 
}

onMounted(fetchItems)
</script>

<template>
  


<div v-if="showCreateModal" class="modal-overlay" @click.self="showCreateModal = false">
  <div class="modal-content">
  <h2>Новый товар</h2>
  
  <div class="form-group">
    <input v-model="newItem.title" type="text" placeholder="Название" class="auth-input">
    <input v-model.number="newItem.price" type="number" placeholder="Цена" class="auth-input">
    <input v-model.number="newItem.price_usdt" type="number" placeholder="Цена USDT" class="auth-input">
    <textarea v-model="newItem.description" placeholder="Описание" class="auth-input"></textarea>
    <input v-model="newItem.image_url" type="text" placeholder="Ссылка на фото" class="auth-input">
  </div> <button @click="handleCreateItem" class="buy-btn">
    Создать товар
  </button>
  </div>
</div>
  <div v-if="showAuthModal" class="modal-overlay" @click.self="showAuthModal = false">
  <div class="modal-content">
    <h2>{{ authMode === 'login' ? 'Вход' : 'Регистрация' }}</h2>
    
    <div class="form-group">

  <input
    v-model="authForm.username"
    type="text"
    placeholder="Придумайте логин"
    class="auth-input"
  >
  <input
    v-model="authForm.password"
    type="text"
    placeholder="Придумайте пароль"
    class="auth-input"
  >

  
</div>

<button 
  @click="authMode === 'login' ? handleLogin() : handleRegister()" 
  class="buy-btn"
>
  {{ authMode === 'login' ? 'Войти' : 'Зарегистрироваться' }}
</button>

    <p @click="authMode = authMode === 'login' ? 'register' : 'login'" class="switch-mode">
      {{ authMode === 'login' ? 'Нет аккаунта? Регистрация' : 'Уже есть аккаунт? Войти' }}
    </p>
  </div>
</div>
  <div class="container">
    <header class="header">
  <div class="left-action">
    <button 
      v-if="isLoggedIn" 
      @click="showCreateModal = true" 
      class="action-btn create-btn"
    >
      + Добавить товар
    </button>
  </div>
  
  <h1 class="logo">Freelance Armor Hub</h1>

  <div class="right-action">
    <button v-if="isLoggedIn" @click="logout" class="action-btn auth-btn">Выйти</button>
    <button v-else @click="openAuth" class="action-btn auth-btn">Войти</button>
  </div>
</header>
    <div v-if="showAuthModal" class="modal-overlay" @click.self="showAuthModal = false">
  <div class="modal-content">
    <h2>{{ authMode === 'login' ? 'Вход' : 'Регистрация' }}</h2>
    
    <div class="form-group">
      <input 
        v-model="authForm.username" 
        type="text" 
        placeholder="Username" 
        class="auth-input"
      >
      <input 
        v-model="authForm.password" 
        type="password" 
        placeholder="Password" 
        class="auth-input"
      >
    </div>

    <button @click="handleAuth" class="buy-btn">
      {{ authMode === 'login' ? 'Войти' : 'Создать аккаунт' }}
    </button>

    <p @click="authMode = authMode === 'login' ? 'register' : 'login'" class="switch-mode">
      {{ authMode === 'login' ? 'Нет аккаунта? Регистрация' : 'Уже есть аккаунт? Войти' }}
    </p>
  </div>
</div>

    <main class="grid">
      <div v-for="item in items" :key="item.id" class="card">
        <div class="image-container">
          <img :src="item.image_url || 'https://via.placeholder.com/300'" alt="Skin">
        </div>
        <h2>{{ item.title }}</h2>
        <p class="desc">{{ item.description }}</p>
        <div class="price-tag">
          <span class="robux">{{ item.price?.toLocaleString() }} R$</span>
          <span class="usdt">{{ item.price_usdt }} USDT</span>
        </div>
        <button class="buy-btn">Купить сейчас</button>
      </div>
    </main>
  </div>
</template>

<style>
body { background: #0f0f0f; color: white; font-family: sans-serif; margin: 0; }
.container { max-width: 1200px; margin: 0 auto; padding: 20px; }
header { text-align: center; margin-bottom: 50px; position: relative; }
h1 { color: #00ff88; font-size: 2.5rem; text-shadow: 0 0 10px rgba(0,255,136,0.3); }

.logout-btn {
  background: transparent; border: 1px solid #00ff88; color: #00ff88;
  padding: 8px 16px; border-radius: 5px; cursor: pointer;
  position: relative; 
  z-index: 10;        
  cursor: pointer;
}

.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 20px; }
.card { background: #1a1a1a; border: 1px solid #333; padding: 20px; border-radius: 15px; transition: 0.3s; }
.card:hover { transform: translateY(-10px); border-color: #00ff88; box-shadow: 0 10px 30px rgba(0,0,0,0.5); }

img { width: 100%; border-radius: 10px; }
.price-tag { display: flex; justify-content: space-between; margin: 15px 0; font-weight: bold; }
.robux { color: #5bc0de; }
.usdt { color: #00ff88; }
.buy-btn { width: 100%; background: #00ff88; border: none; padding: 12px; border-radius: 8px; font-weight: bold; cursor: pointer; transition: 0.3s; }
.buy-btn:hover { background: #00cc6e; }
.modal-overlay {
  position: fixed; top: 0; left: 0; width: 100%; height: 100%;
  background: rgba(0, 0, 0, 0.85); display: flex; align-items: center; justify-content: center; z-index: 1000;
}
.modal-content {
  background: #1a1a1a; padding: 40px; border-radius: 20px; border: 1px solid #00ff88;
  width: 100%; max-width: 400px; text-align: center; box-shadow: 0 0 30px rgba(0, 255, 136, 0.2);
}
.auth-input {
  width: 100%; background: #0f0f0f; border: 1px solid #333; padding: 12px;
  margin-bottom: 15px; border-radius: 8px; color: white; outline: none;
}
.auth-input:focus { border-color: #00ff88; }
.switch-mode { margin-top: 15px; font-size: 0.9rem; color: #888; cursor: pointer; text-decoration: underline; }
.switch-mode:hover { color: #00ff88; }
.header {
  display: flex;
  justify-content: space-between; 
  align-items: center; 
  padding: 20px 40px;
  margin-bottom: 50px;
  background: rgba(15, 15, 15, 0.8); 
  border-bottom: 1px solid rgba(0, 255, 136, 0.1); 
}

.left-action, .right-action {
  flex: 1; 
  display: flex;
}

.right-action {
  justify-content: flex-end; 
}

.logo {
  flex: 0 0 auto; 
  margin: 0 20px;
  font-size: 2rem;
}

.logout-btn {
  background-color: transparent;
  border: none;
  color: #fff;
  padding: 10px 16px;
  font-family: inherit;
  font-weight: 500;
  cursor: pointer;
  border-radius: 8px;
  transition: all 0.2s ease;
  white-space: nowrap; 
}

.logout-btn:hover {
  background-color: rgba(0, 255, 136, 0.1);
  color: #00ff88;
}

.modal-content {
  display: flex;
  flex-direction: column;
  
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 15px;
  
  flex: none; 
}


.create-submit-btn {
  display: block;
  width: 100%;
  margin-top: 30px; 
  padding: 14px;
  background-color: #00ff88;
  color: #000;
  border: none;
  border-radius: 8px;
  font-weight: 800; 
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.2s ease;
  box-shadow: 0 4px 15px rgba(0, 255, 136, 0.2); 
}

.create-submit-btn:hover {
  background-color: #05ff81;
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(0, 255, 136, 0.4);
}

.submit-create-btn {
  display: block !important; 
  width: 100% !important;
  margin-top: 35px !important; 
  padding: 15px !important;
  background-color: #00ff88 !important;
  color: #000 !important;
  border: none !important;
  border-radius: 10px !important;
  font-weight: 800 !important;
  font-size: 1.1rem !important;
  cursor: pointer;
  transition: all 0.2s ease;
}

.submit-create-btn:hover {
  background-color: #05ff81 !important;
  transform: translateY(-3px);
  box-shadow: 0 10px 20px rgba(0, 255, 136, 0.3);
}


.modal-content {
  height: auto !important; 
  display: block !important; 
  padding: 30px !important;
}

.form-group {
  margin-bottom: 20px !important; 
}






.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px 40px;
  background: rgba(15, 15, 15, 0.8);
  border-bottom: 1px solid rgba(0, 255, 136, 0.1);
}

.left-action, .right-action {
  flex: 1; 
  display: flex;
  align-items: center;
}

.right-action {
  justify-content: flex-end;
}


.action-btn {
  background: transparent;
  border: 1px solid #00ff88;
  color: #00ff88;
  padding: 10px 18px;
  border-radius: 8px;
  cursor: pointer; 
  font-family: inherit;
  font-weight: 500;
  transition: all 0.2s ease;
  position: relative; 
  z-index: 5;         
  white-space: nowrap;
}

.action-btn:hover {
  background: rgba(0, 255, 136, 0.1);
  box-shadow: 0 0 15px rgba(0, 255, 136, 0.2);
}

.logo {
  flex: 0 0 auto; 
  margin: 0 20px;
  font-size: 2rem;
  text-shadow: 0 0 10px rgba(0, 255, 136, 0.3);
}

</style>