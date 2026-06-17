from __future__ import annotations

import streamlit as st

from model import Proyecto
from storage import cargar_proyectos, guardar_proyecto

st.set_page_config(page_title="SGR - Sistema de Generación de Requisitos", layout="centered")

st.title("Sistema de Generación de Requisitos (SGR)")
st.markdown("Registre un nuevo proyecto de software para iniciar el análisis de requisitos.")


def _inicializar_estado():
    if "proyectos" not in st.session_state:
        st.session_state.proyectos = cargar_proyectos()
    if "mensaje_exito" not in st.session_state:
        st.session_state.mensaje_exito = None


_inicializar_estado()


with st.form(key="formulario_proyecto", clear_on_submit=True):
    nombre = st.text_input("Nombre del Proyecto", placeholder="Ej: Sistema de Ventas")
    descripcion = st.text_area("Descripción Técnica Base", placeholder="Describa el propósito del proyecto...")
    guardar_click = st.form_submit_button("Guardar")

    if guardar_click:
        errores = []
        if not nombre.strip():
            errores.append("El nombre del proyecto es obligatorio.")
        elif len(nombre.strip()) < 3:
            errores.append("El nombre del proyecto debe tener al menos 3 caracteres.")
        if not descripcion.strip():
            errores.append("La descripción técnica base no puede estar vacía.")

        if errores:
            for error in errores:
                st.error(error)
        else:
            try:
                proyecto = Proyecto(nombre=nombre.strip(), descripcion_base=descripcion.strip())
                guardar_proyecto(proyecto)
                st.session_state.mensaje_exito = f"Proyecto '{proyecto.nombre}' creado exitosamente (ID: {proyecto.id})"
                st.session_state.proyectos = cargar_proyectos()
                st.rerun()
            except Exception as e:
                st.error(f"Error al crear el proyecto: {e}")

if st.session_state.mensaje_exito:
    st.success(st.session_state.mensaje_exito)
    st.session_state.mensaje_exito = None

st.divider()
st.subheader("Proyectos Registrados")

if not st.session_state.proyectos:
    st.info("No hay proyectos registrados aún.")
else:
    for p in st.session_state.proyectos:
        with st.container(border=True):
            col1, col2 = st.columns([3, 1])
            with col1:
                st.markdown(f"**{p.nombre}**")
                st.caption(f"ID: {p.id}")
            with col2:
                st.markdown(f"Estado: `{p.estado.value}`")
            st.markdown(f"*{p.descripcion_base}*")
            st.caption(f"Creado: {p.fecha_creacion.strftime('%Y-%m-%d %H:%M:%S UTC')}")
