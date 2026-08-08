USE [master]
GO
/****** Object:  Database [DWHOpiniones]    Script Date: 08/08/2026 8:40:50 ******/
CREATE DATABASE [DWHOpiniones]
 CONTAINMENT = NONE
 ON  PRIMARY 
( NAME = N'Opiniones', FILENAME = N'C:\Data\Opiniones.mdf' , SIZE = 8192KB , MAXSIZE = UNLIMITED, FILEGROWTH = 65536KB ), 
 FILEGROUP [CURRENT] 
( NAME = N'Opiniones_current_data', FILENAME = N'C:\Data\CURRENT\Opiniones_current_data.ndf' , SIZE = 8192KB , MAXSIZE = UNLIMITED, FILEGROWTH = 65536KB ), 
 FILEGROUP [HISTORY] 
( NAME = N'Opiniones_history_data', FILENAME = N'C:\Data\HISTORY\Opiniones_history_data.ndf' , SIZE = 8192KB , MAXSIZE = UNLIMITED, FILEGROWTH = 65536KB )
 LOG ON 
( NAME = N'Opiniones_log', FILENAME = N'C:\Data\Opiniones_log.ldf' , SIZE = 8192KB , MAXSIZE = 2048GB , FILEGROWTH = 65536KB )
 WITH CATALOG_COLLATION = DATABASE_DEFAULT, LEDGER = OFF
GO
ALTER DATABASE [DWHOpiniones] SET COMPATIBILITY_LEVEL = 160
GO
IF (1 = FULLTEXTSERVICEPROPERTY('IsFullTextInstalled'))
begin
EXEC [DWHOpiniones].[dbo].[sp_fulltext_database] @action = 'enable'
end
GO
ALTER DATABASE [DWHOpiniones] SET ANSI_NULL_DEFAULT OFF 
GO
ALTER DATABASE [DWHOpiniones] SET ANSI_NULLS OFF 
GO
ALTER DATABASE [DWHOpiniones] SET ANSI_PADDING OFF 
GO
ALTER DATABASE [DWHOpiniones] SET ANSI_WARNINGS OFF 
GO
ALTER DATABASE [DWHOpiniones] SET ARITHABORT OFF 
GO
ALTER DATABASE [DWHOpiniones] SET AUTO_CLOSE OFF 
GO
ALTER DATABASE [DWHOpiniones] SET AUTO_SHRINK OFF 
GO
ALTER DATABASE [DWHOpiniones] SET AUTO_UPDATE_STATISTICS ON 
GO
ALTER DATABASE [DWHOpiniones] SET CURSOR_CLOSE_ON_COMMIT OFF 
GO
ALTER DATABASE [DWHOpiniones] SET CURSOR_DEFAULT  GLOBAL 
GO
ALTER DATABASE [DWHOpiniones] SET CONCAT_NULL_YIELDS_NULL OFF 
GO
ALTER DATABASE [DWHOpiniones] SET NUMERIC_ROUNDABORT OFF 
GO
ALTER DATABASE [DWHOpiniones] SET QUOTED_IDENTIFIER OFF 
GO
ALTER DATABASE [DWHOpiniones] SET RECURSIVE_TRIGGERS OFF 
GO
ALTER DATABASE [DWHOpiniones] SET  DISABLE_BROKER 
GO
ALTER DATABASE [DWHOpiniones] SET AUTO_UPDATE_STATISTICS_ASYNC OFF 
GO
ALTER DATABASE [DWHOpiniones] SET DATE_CORRELATION_OPTIMIZATION OFF 
GO
ALTER DATABASE [DWHOpiniones] SET TRUSTWORTHY OFF 
GO
ALTER DATABASE [DWHOpiniones] SET ALLOW_SNAPSHOT_ISOLATION OFF 
GO
ALTER DATABASE [DWHOpiniones] SET PARAMETERIZATION SIMPLE 
GO
ALTER DATABASE [DWHOpiniones] SET READ_COMMITTED_SNAPSHOT OFF 
GO
ALTER DATABASE [DWHOpiniones] SET HONOR_BROKER_PRIORITY OFF 
GO
ALTER DATABASE [DWHOpiniones] SET RECOVERY SIMPLE 
GO
ALTER DATABASE [DWHOpiniones] SET  MULTI_USER 
GO
ALTER DATABASE [DWHOpiniones] SET PAGE_VERIFY CHECKSUM  
GO
ALTER DATABASE [DWHOpiniones] SET DB_CHAINING OFF 
GO
ALTER DATABASE [DWHOpiniones] SET FILESTREAM( NON_TRANSACTED_ACCESS = OFF ) 
GO
ALTER DATABASE [DWHOpiniones] SET TARGET_RECOVERY_TIME = 60 SECONDS 
GO
ALTER DATABASE [DWHOpiniones] SET DELAYED_DURABILITY = DISABLED 
GO
ALTER DATABASE [DWHOpiniones] SET ACCELERATED_DATABASE_RECOVERY = OFF  
GO
ALTER DATABASE [DWHOpiniones] SET QUERY_STORE = ON
GO
ALTER DATABASE [DWHOpiniones] SET QUERY_STORE (OPERATION_MODE = READ_WRITE, CLEANUP_POLICY = (STALE_QUERY_THRESHOLD_DAYS = 30), DATA_FLUSH_INTERVAL_SECONDS = 900, INTERVAL_LENGTH_MINUTES = 60, MAX_STORAGE_SIZE_MB = 1000, QUERY_CAPTURE_MODE = AUTO, SIZE_BASED_CLEANUP_MODE = AUTO, MAX_PLANS_PER_QUERY = 200, WAIT_STATS_CAPTURE_MODE = ON)
GO
USE [DWHOpiniones]
GO
/****** Object:  Table [dbo].[Dim_Cliente]    Script Date: 08/08/2026 8:40:50 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[Dim_Cliente](
	[IdCliente] [int] NOT NULL,
	[NombreCliente] [varchar](100) NOT NULL,
	[Email] [varchar](100) NOT NULL,
	[Pais] [varchar](50) NULL,
	[Edad] [int] NULL,
	[TipoCliente] [varchar](30) NULL,
 CONSTRAINT [PK_Dim_Cliente] PRIMARY KEY CLUSTERED 
(
	[IdCliente] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [CURRENT]
) ON [CURRENT]
GO
/****** Object:  Table [dbo].[Dim_Producto]    Script Date: 08/08/2026 8:40:50 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[Dim_Producto](
	[IdProducto] [int] NOT NULL,
	[NombreProducto] [varchar](100) NOT NULL,
	[NombreCategoria] [varchar](50) NOT NULL,
 CONSTRAINT [PK_Dim_Producto] PRIMARY KEY CLUSTERED 
(
	[IdProducto] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [CURRENT]
) ON [CURRENT]
GO
/****** Object:  Table [dbo].[Dim_Fuente]    Script Date: 08/08/2026 8:40:50 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[Dim_Fuente](
	[IdFuente] [int] NOT NULL,
	[TipoFuente] [varchar](30) NOT NULL,
 CONSTRAINT [PK_Dim_Fuente] PRIMARY KEY CLUSTERED 
(
	[IdFuente] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [CURRENT]
) ON [CURRENT]
GO
/****** Object:  Table [dbo].[Dim_Plataforma]    Script Date: 08/08/2026 8:40:50 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[Dim_Plataforma](
	[IdPlataforma] [int] NOT NULL,
	[NombrePlataforma] [varchar](50) NOT NULL,
 CONSTRAINT [PK_Dim_Plataforma] PRIMARY KEY CLUSTERED 
(
	[IdPlataforma] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [CURRENT]
) ON [CURRENT]
GO
/****** Object:  Table [dbo].[Dim_Tiempo]    Script Date: 08/08/2026 8:40:50 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[Dim_Tiempo](
	[IdTiempo] [int] NOT NULL,
	[Fecha] [date] NOT NULL,
	[Anio] [int] NOT NULL,
	[Trimestre] [int] NOT NULL,
	[Mes] [int] NOT NULL,
	[NombreMes] [varchar](15) NOT NULL,
	[Dia] [int] NOT NULL,
	[DiaSemana] [varchar](15) NOT NULL,
 CONSTRAINT [PK_Dim_Tiempo] PRIMARY KEY CLUSTERED 
(
	[IdTiempo] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [CURRENT]
) ON [CURRENT]
GO
/****** Object:  Table [dbo].[Dim_Sentimiento]    Script Date: 08/08/2026 8:40:50 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[Dim_Sentimiento](
	[IdSentimiento] [int] NOT NULL,
	[Clasificacion] [varchar](20) NOT NULL,
 CONSTRAINT [PK_Dim_Sentimiento] PRIMARY KEY CLUSTERED 
(
	[IdSentimiento] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [HISTORY]
) ON [HISTORY]
GO
/****** Object:  Table [dbo].[Fact_Opiniones]    Script Date: 08/08/2026 8:40:50 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[Fact_Opiniones](
	[IdOpinion] [int] NOT NULL,
	[IdCliente] [int] NOT NULL,
	[IdProducto] [int] NOT NULL,
	[IdFuente] [int] NOT NULL,
	[IdPlataforma] [int] NULL,
	[IdTiempo] [int] NOT NULL,
	[IdSentimiento] [int] NULL,
	[Comentario] [nvarchar](max) NOT NULL,
	[PuntajeSatisfaccion] [int] NULL,
 CONSTRAINT [PK_Fact_Opiniones] PRIMARY KEY CLUSTERED 
(
	[IdOpinion] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [PRIMARY]
) ON [PRIMARY] TEXTIMAGE_ON [PRIMARY]
GO
/****** Object:  View [dbo].[vw_DetalleOpiniones]    Script Date: 08/08/2026 8:40:50 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO

/* =====================================================================
   3) VISTAS ANALITICAS
   ===================================================================== */

CREATE VIEW [dbo].[vw_DetalleOpiniones] AS
SELECT
    f.IdOpinion,
    c.NombreCliente,
    c.Pais,
    c.TipoCliente,
    p.NombreProducto,
    p.NombreCategoria,
    fu.TipoFuente,
    pl.NombrePlataforma,
    t.Fecha,
    t.Anio,
    t.Trimestre,
    t.Mes,
    s.Clasificacion,
    f.PuntajeSatisfaccion,
    f.Comentario
FROM Fact_Opiniones f
INNER JOIN Dim_Cliente c   ON f.IdCliente = c.IdCliente
INNER JOIN Dim_Producto p  ON f.IdProducto = p.IdProducto
INNER JOIN Dim_Fuente fu   ON f.IdFuente = fu.IdFuente
LEFT JOIN  Dim_Plataforma pl ON f.IdPlataforma = pl.IdPlataforma
INNER JOIN Dim_Tiempo t    ON f.IdTiempo = t.IdTiempo
LEFT JOIN  Dim_Sentimiento s ON f.IdSentimiento = s.IdSentimiento;
GO
/****** Object:  View [dbo].[vw_SatisfaccionPorProducto]    Script Date: 08/08/2026 8:40:50 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO

-- % de satisfaccion y conteo de opiniones por producto
CREATE VIEW [dbo].[vw_SatisfaccionPorProducto] AS
SELECT
    p.IdProducto,
    p.NombreProducto,
    p.NombreCategoria,
    COUNT(f.IdOpinion) AS TotalComentarios,
    AVG(CAST(f.PuntajeSatisfaccion AS FLOAT)) AS PromedioSatisfaccion,
    SUM(CASE WHEN s.Clasificacion = 'Positivo' THEN 1 ELSE 0 END) AS TotalPositivos,
    SUM(CASE WHEN s.Clasificacion = 'Negativo' THEN 1 ELSE 0 END) AS TotalNegativos,
    SUM(CASE WHEN s.Clasificacion = 'Neutro'   THEN 1 ELSE 0 END) AS TotalNeutros
FROM Fact_Opiniones f
INNER JOIN Dim_Producto p ON f.IdProducto = p.IdProducto
LEFT JOIN Dim_Sentimiento s ON f.IdSentimiento = s.IdSentimiento
GROUP BY p.IdProducto, p.NombreProducto, p.NombreCategoria;
GO
/****** Object:  View [dbo].[vw_TendenciaMensual]    Script Date: 08/08/2026 8:40:50 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO

-- Tendencia mensual de satisfaccion (para "tendencias a lo largo del tiempo")
CREATE VIEW [dbo].[vw_TendenciaMensual] AS
SELECT
    t.Anio,
    t.Mes,
    t.NombreMes,
    COUNT(f.IdOpinion) AS TotalComentarios,
    AVG(CAST(f.PuntajeSatisfaccion AS FLOAT)) AS PromedioSatisfaccion
FROM Fact_Opiniones f
INNER JOIN Dim_Tiempo t ON f.IdTiempo = t.IdTiempo
GROUP BY t.Anio, t.Mes, t.NombreMes;
GO
/****** Object:  View [dbo].[vw_ComparativaCanales]    Script Date: 08/08/2026 8:40:50 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO

-- Comparativa entre canales (encuesta / resena web / red social)
CREATE VIEW [dbo].[vw_ComparativaCanales] AS
SELECT
    fu.TipoFuente,
    COUNT(f.IdOpinion) AS TotalComentarios,
    AVG(CAST(f.PuntajeSatisfaccion AS FLOAT)) AS PromedioSatisfaccion,
    SUM(CASE WHEN s.Clasificacion = 'Negativo' THEN 1 ELSE 0 END) * 1.0
        / NULLIF(COUNT(f.IdOpinion), 0) AS ProporcionNegativos
FROM Fact_Opiniones f
INNER JOIN Dim_Fuente fu ON f.IdFuente = fu.IdFuente
LEFT JOIN Dim_Sentimiento s ON f.IdSentimiento = s.IdSentimiento
GROUP BY fu.TipoFuente;
GO
/****** Object:  Index [IX_Fact_Cliente]    Script Date: 08/08/2026 8:40:50 ******/
CREATE NONCLUSTERED INDEX [IX_Fact_Cliente] ON [dbo].[Fact_Opiniones]
(
	[IdCliente] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [PRIMARY]
GO
/****** Object:  Index [IX_Fact_Fuente]    Script Date: 08/08/2026 8:40:50 ******/
CREATE NONCLUSTERED INDEX [IX_Fact_Fuente] ON [dbo].[Fact_Opiniones]
(
	[IdFuente] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [PRIMARY]
GO
/****** Object:  Index [IX_Fact_Producto]    Script Date: 08/08/2026 8:40:50 ******/
CREATE NONCLUSTERED INDEX [IX_Fact_Producto] ON [dbo].[Fact_Opiniones]
(
	[IdProducto] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [PRIMARY]
GO
/****** Object:  Index [IX_Fact_Sentimiento]    Script Date: 08/08/2026 8:40:50 ******/
CREATE NONCLUSTERED INDEX [IX_Fact_Sentimiento] ON [dbo].[Fact_Opiniones]
(
	[IdSentimiento] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [PRIMARY]
GO
/****** Object:  Index [IX_Fact_Tiempo]    Script Date: 08/08/2026 8:40:50 ******/
CREATE NONCLUSTERED INDEX [IX_Fact_Tiempo] ON [dbo].[Fact_Opiniones]
(
	[IdTiempo] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [PRIMARY]
GO
ALTER TABLE [dbo].[Fact_Opiniones]  WITH CHECK ADD  CONSTRAINT [FK_Fact_Cliente] FOREIGN KEY([IdCliente])
REFERENCES [dbo].[Dim_Cliente] ([IdCliente])
GO
ALTER TABLE [dbo].[Fact_Opiniones] CHECK CONSTRAINT [FK_Fact_Cliente]
GO
ALTER TABLE [dbo].[Fact_Opiniones]  WITH CHECK ADD  CONSTRAINT [FK_Fact_Fuente] FOREIGN KEY([IdFuente])
REFERENCES [dbo].[Dim_Fuente] ([IdFuente])
GO
ALTER TABLE [dbo].[Fact_Opiniones] CHECK CONSTRAINT [FK_Fact_Fuente]
GO
ALTER TABLE [dbo].[Fact_Opiniones]  WITH CHECK ADD  CONSTRAINT [FK_Fact_Plataforma] FOREIGN KEY([IdPlataforma])
REFERENCES [dbo].[Dim_Plataforma] ([IdPlataforma])
GO
ALTER TABLE [dbo].[Fact_Opiniones] CHECK CONSTRAINT [FK_Fact_Plataforma]
GO
ALTER TABLE [dbo].[Fact_Opiniones]  WITH CHECK ADD  CONSTRAINT [FK_Fact_Producto] FOREIGN KEY([IdProducto])
REFERENCES [dbo].[Dim_Producto] ([IdProducto])
GO
ALTER TABLE [dbo].[Fact_Opiniones] CHECK CONSTRAINT [FK_Fact_Producto]
GO
ALTER TABLE [dbo].[Fact_Opiniones]  WITH CHECK ADD  CONSTRAINT [FK_Fact_Sentimiento] FOREIGN KEY([IdSentimiento])
REFERENCES [dbo].[Dim_Sentimiento] ([IdSentimiento])
GO
ALTER TABLE [dbo].[Fact_Opiniones] CHECK CONSTRAINT [FK_Fact_Sentimiento]
GO
ALTER TABLE [dbo].[Fact_Opiniones]  WITH CHECK ADD  CONSTRAINT [FK_Fact_Tiempo] FOREIGN KEY([IdTiempo])
REFERENCES [dbo].[Dim_Tiempo] ([IdTiempo])
GO
ALTER TABLE [dbo].[Fact_Opiniones] CHECK CONSTRAINT [FK_Fact_Tiempo]
GO
/****** Object:  StoredProcedure [dbo].[sp_InsertarDimCliente]    Script Date: 08/08/2026 8:40:50 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO

/* =====================================================================
   4) PROCEDIMIENTOS ALMACENADOS DE CARGA (usados por el ETL)
   ===================================================================== */

CREATE PROCEDURE [dbo].[sp_InsertarDimCliente]
    @IdCliente INT, @NombreCliente VARCHAR(100), @Email VARCHAR(100),
    @Pais VARCHAR(50) = NULL, @Edad INT = NULL, @TipoCliente VARCHAR(30) = NULL
AS
BEGIN
    SET NOCOUNT ON;
    INSERT INTO Dim_Cliente (IdCliente, NombreCliente, Email, Pais, Edad, TipoCliente)
    VALUES (@IdCliente, @NombreCliente, @Email, @Pais, @Edad, @TipoCliente);
END;
GO
/****** Object:  StoredProcedure [dbo].[sp_InsertarDimFuente]    Script Date: 08/08/2026 8:40:51 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO

CREATE PROCEDURE [dbo].[sp_InsertarDimFuente]
    @IdFuente INT, @TipoFuente VARCHAR(30)
AS
BEGIN
    SET NOCOUNT ON;
    INSERT INTO Dim_Fuente (IdFuente, TipoFuente)
    VALUES (@IdFuente, @TipoFuente);
END;
GO
/****** Object:  StoredProcedure [dbo].[sp_InsertarDimPlataforma]    Script Date: 08/08/2026 8:40:51 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO

CREATE PROCEDURE [dbo].[sp_InsertarDimPlataforma]
    @IdPlataforma INT, @NombrePlataforma VARCHAR(50)
AS
BEGIN
    SET NOCOUNT ON;
    INSERT INTO Dim_Plataforma (IdPlataforma, NombrePlataforma)
    VALUES (@IdPlataforma, @NombrePlataforma);
END;
GO
/****** Object:  StoredProcedure [dbo].[sp_InsertarDimProducto]    Script Date: 08/08/2026 8:40:51 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO

CREATE PROCEDURE [dbo].[sp_InsertarDimProducto]
    @IdProducto INT, @NombreProducto VARCHAR(100), @NombreCategoria VARCHAR(50)
AS
BEGIN
    SET NOCOUNT ON;
    INSERT INTO Dim_Producto (IdProducto, NombreProducto, NombreCategoria)
    VALUES (@IdProducto, @NombreProducto, @NombreCategoria);
END;
GO
/****** Object:  StoredProcedure [dbo].[sp_InsertarDimSentimiento]    Script Date: 08/08/2026 8:40:51 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO

CREATE PROCEDURE [dbo].[sp_InsertarDimSentimiento]
    @IdSentimiento INT, @Clasificacion VARCHAR(20)
AS
BEGIN
    SET NOCOUNT ON;
    INSERT INTO Dim_Sentimiento (IdSentimiento, Clasificacion)
    VALUES (@IdSentimiento, @Clasificacion);
END;
GO
/****** Object:  StoredProcedure [dbo].[sp_InsertarDimTiempo]    Script Date: 08/08/2026 8:40:51 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO

CREATE PROCEDURE [dbo].[sp_InsertarDimTiempo]
    @IdTiempo INT, @Fecha DATE
AS
BEGIN
    SET NOCOUNT ON;
    INSERT INTO Dim_Tiempo (IdTiempo, Fecha, Anio, Trimestre, Mes, NombreMes, Dia, DiaSemana)
    VALUES (
        @IdTiempo, @Fecha,
        YEAR(@Fecha), DATEPART(QUARTER, @Fecha), MONTH(@Fecha),
        DATENAME(MONTH, @Fecha), DAY(@Fecha), DATENAME(WEEKDAY, @Fecha)
    );
END;
GO
/****** Object:  StoredProcedure [dbo].[sp_InsertarFactOpinion]    Script Date: 08/08/2026 8:40:51 ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO

CREATE PROCEDURE [dbo].[sp_InsertarFactOpinion]
    @IdOpinion INT, @IdCliente INT, @IdProducto INT, @IdFuente INT,
    @IdPlataforma INT = NULL, @IdTiempo INT, @IdSentimiento INT = NULL,
    @Comentario NVARCHAR(MAX), @PuntajeSatisfaccion INT = NULL
AS
BEGIN
    SET NOCOUNT ON;
    INSERT INTO Fact_Opiniones
        (IdOpinion, IdCliente, IdProducto, IdFuente, IdPlataforma,
         IdTiempo, IdSentimiento, Comentario, PuntajeSatisfaccion)
    VALUES
        (@IdOpinion, @IdCliente, @IdProducto, @IdFuente, @IdPlataforma,
         @IdTiempo, @IdSentimiento, @Comentario, @PuntajeSatisfaccion);
END;
GO
USE [master]
GO
ALTER DATABASE [DWHOpiniones] SET  READ_WRITE 
GO
